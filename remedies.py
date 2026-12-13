REMEDIES = {
    "Apple___Apple_scab": {
        "summary": "Fungal infection causing olive-green to dark velvety spots on leaves and fruit.",
        "actions": [
            "Rake and destroy fallen leaves in autumn to reduce overwintering fungal spores.",
            "Prune interior branches to improve airflow and speed up leaf drying after rain or dew.",
            "Avoid overhead watering; water at the base of the tree.",
            "Apply a registered fungicide suitable for apple scab according to local agricultural extension guidelines."
        ],
    },
    "Apple___Black_rot": {
        "summary": "Fungal disease causing leaf spots ('frogeye' lesions), branch cankers, and fruit rot.",
        "actions": [
            "Prune out dead wood, twigs, and cankers at least 6–8 inches below visible damage, disinfecting tools between cuts.",
            "Remove mummified fruits and fallen debris from the orchard or garden.",
            "Maintain tree vigor with balanced fertilization and proper spacing.",
            "Follow local extension recommendations for protective fungicide sprays during susceptible stages."
        ],
    },
    "Potato___Early_blight": {
        "summary": "Fungal disease producing dark concentric 'target-like' spots starting on older lower leaves.",
        "actions": [
            "Remove and dispose of heavily infected lower leaves away from the crop.",
            "Water at soil level in the morning rather than wetting foliage late in the day.",
            "Rotate potatoes/solanaceous crops with non-host crops (such as legumes or grains) across seasons.",
            "Use recommended protectant fungicides if spots spread rapidly during warm, humid weather."
        ],
    },
    "Potato___Late_blight": {
        "summary": "Aggressive oomycete disease causing water-soaked dark patches and white mold growth in humid weather.",
        "actions": [
            "Immediately rogue out and destroy severely infected plants (bag or burn/bury deeply per local rules) to stop rapid spread.",
            "Avoid excess nitrogen fertilizer, which encourages lush, vulnerable foliage.",
            "Improve drainage and avoid overhead irrigation during cool, wet periods.",
            "Consult local agricultural extension guidance promptly for approved late-blight management measures."
        ],
    },
    "Tomato___Bacterial_spot": {
        "summary": "Bacterial disease causing small dark water-soaked spots with yellow halos on leaves and fruit.",
        "actions": [
            "Use certified disease-free seeds and transplants; avoid working among wet plants.",
            "Sanitize pruning tools and stakes regularly, and remove heavily diseased plant debris after harvest.",
            "Switch to drip or base watering to keep foliage dry.",
            "Consult local agricultural extension advice for copper-based bactericide options where appropriate."
        ],
    },
    "Tomato___Healthy": {
        "summary": "No disease detected; the leaf shows healthy characteristics.",
        "actions": [
            "Maintain consistent soil moisture without waterlogging.",
            "Provide adequate sunlight and balanced nutrients.",
            "Inspect leaves weekly so early pests or spots are caught right away."
        ],
    },
}

DEFAULT_HEALTHY_REMEDY = {
    "summary": "Leaf appears healthy with no disease detected.",
    "actions": [
        "Continue regular watering, sunlight, and balanced care for this plant.",
        "Monitor leaves periodically for early signs of spots, yellowing, or pests."
    ],
}

DEFAULT_DISEASE_REMEDY = {
    "summary": "Disease detected on the leaf. Specific treatment depends on exact crop and local conditions.",
    "actions": [
        "Isolate or prune visibly infected leaves/stems cleanly and dispose of them away from healthy plants.",
        "Avoid overhead watering and keep foliage as dry as possible.",
        "Sanitize gardening tools and verify the exact diagnosis with a local agricultural extension officer or agronomist before applying chemical treatments."
    ],
}


def parse_label(raw_label: str):
    """
    Converts labels like 'Tomato___Early_blight' or 'Tomato___healthy'
    into (plant_name, disease_name, is_healthy).
    """
    if "___" in raw_label:
        plant_part, disease_part = raw_label.split("___", 1)
    else:
        plant_part, disease_part = "Unknown Plant", raw_label

    plant_name = plant_part.replace("_", " ").replace(",", " ").strip()
    disease_clean = disease_part.replace("_", " ").strip()

    is_healthy = disease_clean.lower() == "healthy"
    disease_name = "Healthy (No Disease)" if is_healthy else disease_clean

    return plant_name, disease_name, is_healthy


def get_remedy(raw_label: str, is_healthy: bool):
    if raw_label in REMEDIES:
        return REMEDIES[raw_label]
    return DEFAULT_HEALTHY_REMEDY if is_healthy else DEFAULT_DISEASE_REMEDY