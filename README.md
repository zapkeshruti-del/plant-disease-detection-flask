# Plant Leaf Disease Detection (Flask)

A web application built with **Flask** and **TensorFlow / Keras** that takes a plant or leaf image, identifies the plant and disease status, and displays practical steps to reduce or manage the issue.

## Features
- **Plant & Disease Identification:** Parses predicted labels into plant/crop name and disease name (or healthy status) with confidence score.
- **Actionable Care Steps:** Displays disease overview and recommended management actions from `remedies.py`.
- **Fallback Demo Mode:** Runs with a base MobileNetV2 network if no custom `.keras` model is present yet.

## Project Structure
```text
plant_disease_flask/
├── app.py
├── remedies.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html

Installation & Run
pip install -r requirements.txt
python app.py
