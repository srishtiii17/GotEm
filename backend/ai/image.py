from transformers import pipeline
from PIL import Image


# Load ONE stable deepfake model
detector = pipeline(
    "image-classification",
    model="prithivMLmods/Deep-Fake-Detector-Model"
)


def check_image(image_path: str):

    # Open image safely
    img = Image.open(image_path).convert("RGB")

    # Run model
    result = detector(img)[0]

    label = result["label"]
    score = result["score"] * 100

    label_lower = label.lower()

    # Decide final label
    if "fake" in label_lower:
        final_label = "Fake"
    else:
        final_label = "Real"

    return {
        "label": final_label,
        "confidence": round(score, 2),
        "raw_label": label
    }
