import os
import uuid
import numpy as np
from flask import Flask, render_template, request
from PIL import Image
import tensorflow as tf

from remedies import get_remedy, parse_label

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

MODEL_PATH = "plant_disease_model.keras"
LABELS_PATH = "class_names.txt"  # One label per line, e.g. Tomato___Early_blight

IMG_SIZE = (224, 224)


def load_class_names():
    if os.path.exists(LABELS_PATH):
        with open(LABELS_PATH, "r", encoding="utf-8") as f:
            names = [line.strip() for line in f if line.strip()]
        if names:
            return names
    # Default sample list if class_names.txt is not provided yet
    return [
        "Apple___Apple_scab",
        "Apple___Black_rot",
        "Potato___Early_blight",
        "Potato___Late_blight",
        "Tomato___Bacterial_spot",
        "Tomato___Healthy",
    ]


class_names = load_class_names()
demo_mode = False

if os.path.exists(MODEL_PATH):
    model = tf.keras.models.load_model(MODEL_PATH)
else:
    # Fallback base network so the web app runs even before you attach a trained .keras model
    model = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
        include_top=True,
        weights="imagenet",
    )
    demo_mode = True


def prepare_image(image_path: str) -> np.ndarray:
    img = Image.open(image_path).convert("RGB").resize(IMG_SIZE)
    arr = np.array(img, dtype=np.float32)
    arr = np.expand_dims(arr, axis=0)
    if demo_mode:
        return tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    return arr / 255.0


def predict_leaf(image_path: str):
    processed = prepare_image(image_path)
    preds = model.predict(processed, verbose=0)[0]

    if demo_mode:
        # Deterministic placeholder selection from sample classes when no fine-tuned model exists yet
        idx = int(np.argmax(preds)) % len(class_names)
        raw_label = class_names[idx]
        confidence = round(float(np.max(preds)) * 100, 1)
    else:
        idx = int(np.argmax(preds))
        raw_label = class_names[idx] if idx < len(class_names) else f"Class_{idx}"
        confidence = round(float(preds[idx]) * 100, 1)

    plant_name, disease_name, is_healthy = parse_label(raw_label)
    remedy = get_remedy(raw_label, is_healthy)

    return {
        "plant_name": plant_name,
        "disease_name": disease_name,
        "is_healthy": is_healthy,
        "confidence": confidence,
        "summary": remedy["summary"],
        "actions": remedy["actions"],
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    uploaded_image = None
    error = None

    if request.method == "POST":
        file = request.files.get("leaf_image")
        if not file or file.filename == "":
            error = "Please upload a plant or leaf image."
        else:
            uid = uuid.uuid4().hex[:8]
            ext = os.path.splitext(file.filename)[1].lower() or ".jpg"
            filename = f"leaf_{uid}{ext}"
            save_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(save_path)

            try:
                result = predict_leaf(save_path)
                uploaded_image = f"uploads/{filename}"
            except Exception as exc:
                error = f"Could not process image: {exc}"

    return render_template(
        "index.html",
        result=result,
        uploaded_image=uploaded_image,
        demo_mode=demo_mode,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)