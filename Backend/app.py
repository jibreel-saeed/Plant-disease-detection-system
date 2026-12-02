import os
import io
import json
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from PIL import Image
import tensorflow as tf
import keras

# ---------- SETUP ----------
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "final_compatible_clean.h5")
CLASS_NAMES_PATH = os.path.join(BASE_DIR, "class_names.json")

IMG_SIZE = (224, 224)

# ---------- LOAD CLASS NAMES ----------
print("Loading class names...")
with open(CLASS_NAMES_PATH, "r") as f:
    CLASS_NAMES = json.load(f)
print("Loaded " + str(len(CLASS_NAMES)) + " classes.")

# ---------- LOAD MODEL ----------
print("Loading model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Model loaded successfully.")

# ---------- DISPLAY NAMES ----------
DISPLAY_NAMES = {
    "Pepper__bell___Bacterial_spot": "Pepper Bell - Bacterial Spot",
    "Pepper__bell___healthy": "Pepper Bell - Healthy",
    "Potato___Early_blight": "Potato - Early Blight",
    "Potato___Late_blight": "Potato - Late Blight",
    "Potato___healthy": "Potato - Healthy",
    "Tomato_Bacterial_spot": "Tomato - Bacterial Spot",
    "Tomato_Early_blight": "Tomato - Early Blight",
    "Tomato_Late_blight": "Tomato - Late Blight",
    "Tomato_Leaf_Mold": "Tomato - Leaf Mold",
    "Tomato_Septoria_leaf_spot": "Tomato - Septoria Leaf Spot",
    "Tomato_Spider_mites_Two_spotted_spider_mite": "Tomato - Spider Mites",
    "Tomato__Target_Spot": "Tomato - Target Spot",
    "Tomato__Tomato_YellowLeaf__Curl_Virus": "Tomato - Yellow Leaf Curl Virus",
    "Tomato__Tomato_mosaic_virus": "Tomato - Mosaic Virus",
    "Tomato_healthy": "Tomato - Healthy"
}

# ---------- TREATMENTS ----------
TREATMENTS = {
    "Pepper__bell___Bacterial_spot": "Apply copper-based bactericide. Remove infected leaves. Avoid overhead watering.",
    "Pepper__bell___healthy": "No disease detected. Maintain regular watering and inspection.",
    "Potato___Early_blight": "Apply fungicide (chlorothalonil or mancozeb). Rotate crops. Remove plant debris.",
    "Potato___Late_blight": "URGENT: Apply fungicide immediately. Destroy infected plants. Avoid overhead irrigation.",
    "Potato___healthy": "No disease detected. Continue normal crop management.",
    "Tomato_Bacterial_spot": "Apply copper-based spray. Remove infected leaves. Do not work with wet plants.",
    "Tomato_Early_blight": "Apply fungicide. Stake plants for airflow. Remove lower infected leaves.",
    "Tomato_Late_blight": "URGENT: Apply fungicide. Remove and destroy infected plants immediately.",
    "Tomato_Leaf_Mold": "Improve ventilation. Apply fungicide. Reduce humidity around plants.",
    "Tomato_Septoria_leaf_spot": "Remove infected leaves. Apply fungicide. Mulch to prevent soil splash.",
    "Tomato_Spider_mites_Two_spotted_spider_mite": "Apply miticide or neem oil. Increase humidity. Remove heavily infested leaves.",
    "Tomato__Target_Spot": "Apply fungicide. Improve air circulation. Avoid overhead watering.",
    "Tomato__Tomato_YellowLeaf__Curl_Virus": "No cure. Remove infected plants. Control whitefly population.",
    "Tomato__Tomato_mosaic_virus": "No cure. Remove infected plants. Disinfect tools. Control aphids.",
    "Tomato_healthy": "No disease detected. Continue regular care and monitoring."
}

# ---------- IMAGE PREPROCESSING ----------
def preprocess_image(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize(IMG_SIZE)
    arr = np.array(img, dtype=np.float32) / 255.0
    return np.expand_dims(arr, axis=0)

# ---------- ROUTES ----------
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "classes": len(CLASS_NAMES),
        "model": "MobileNetV2"
    })

@app.route("/api/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        arr = preprocess_image(file.read())
    except Exception as e:
        return jsonify({"error": "Invalid image: " + str(e)}), 400

    preds = model.predict(arr, verbose=0)[0]
    idx = int(np.argmax(preds))
    confidence = float(preds[idx]) * 100

    top3_idx = np.argsort(preds)[::-1][:3]
    top3 = []
    for i in top3_idx:
        cls = CLASS_NAMES[i]
        top3.append({
            "class": cls,
            "display": DISPLAY_NAMES.get(cls, cls),
            "confidence": round(float(preds[i]) * 100, 2)
        })

    predicted_class = CLASS_NAMES[idx]
    is_healthy = "healthy" in predicted_class.lower()

    return jsonify({
        "predicted_class": predicted_class,
        "display_name": DISPLAY_NAMES.get(predicted_class, predicted_class),
        "confidence": round(confidence, 2),
        "is_healthy": is_healthy,
        "top3": top3,
        "treatment": TREATMENTS.get(predicted_class, "Consult your local agricultural extension officer.")
    })

# ---------- FRONTEND ROUTES ----------

PROJECT_ROOT = os.path.dirname(BASE_DIR)

@app.route("/")
def home():
    return send_from_directory(PROJECT_ROOT, "index.html")

@app.route("/style.css")
def style():
    return send_from_directory(PROJECT_ROOT, "style.css")

@app.route("/script.js")
def script():
    return send_from_directory(PROJECT_ROOT, "script.js")


# ---------- RUN APPLICATION ----------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    print(f"Starting Plant Disease Detection API on port {port}...")
    app.run(host="0.0.0.0", port=port, debug=False