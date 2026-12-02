import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image
import os

# Load trained model once
MODEL_PATH = os.path.join(os.path.dirname(__file__), "plant_classifier.h5")
model = load_model(MODEL_PATH)

IMG_SIZE = 80
CLASS_NAMES = [
    "Healthy",
    "Powdery",
    "Rust"
]


def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)
    return img

def predict_image(image_path: str):
    img = preprocess_image(image_path)

    preds = model.predict(img)[0]
    class_index = np.argmax(preds)
    confidence = float(np.max(preds)) * 100

    return {
        "prediction": CLASS_NAMES[class_index],
        "confidence": f"{confidence:.2f}%"
    }
