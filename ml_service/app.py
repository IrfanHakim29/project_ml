from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pickle
import numpy as np
import os




app = Flask(__name__)
CORS(app)

# Load models and encoders
try:
    model = pickle.load(open("model_pertanian.pkl", "rb"))
    scaler = pickle.load(open("scaler.pkl", "rb"))
    encoders = pickle.load(open("encoders.pkl", "rb"))
    print("✓ Models loaded successfully")
except FileNotFoundError as e:
    print(f"⚠ Warning: {e}")
    print("Make sure model_pertanian.pkl, scaler.pkl, and encoders.pkl exist in the same directory")
    model = None
    scaler = None
    encoders = None


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        # Extract input
        N = data.get("N")
        P = data.get("P")
        K = data.get("K")
        pH = data.get("pH")
        rainfall = data.get("rainfall")
        temperature = data.get("temperature")
        area = data.get("area")
        state = data.get("state")
        crop_type = data.get("crop_type")
        crop = data.get("crop")
        print("=== RAW INPUT FROM REQUEST ===")
        print("state:", state)
        print("crop_type:", crop_type)
        print("crop:", crop)

        # Validate numeric fields
        if any(v is None for v in [N, P, K, pH, rainfall, temperature, area]):
            return jsonify({"error": "Missing numerical fields"}), 400
        
        # Validate categorical fields
        if not all([state, crop_type, crop]):
            return jsonify({"error": "Missing categorical fields"}), 400

        if model is None or scaler is None or encoders is None:
            return jsonify({"error": "Models not loaded"}), 500

        # 🔥 NORMALISASI INPUT (INI KUNCI)
        state = state.strip().lower()
        crop_type = crop_type.strip().lower()
        crop = crop.strip().lower()
        print("=== AFTER NORMALIZE ===")
        print("state:", state)
        print("crop_type:", crop_type)
        print("crop:", crop)

        # 🔥 SAFE ENCODER (ANTI ERROR 500)
        def safe_encode(encoder, value, name):
            print("=== AVAILABLE CLASSES (SAMPLE) ===")
            print("State_Name:", encoders["State_Name"].classes_[:10])
            print("Crop_Type:", encoders["Crop_Type"].classes_)
            print("Crop:", encoders["Crop"].classes_[:10])

            if value not in encoder.classes_:
                raise ValueError(f"{name} '{value}' tidak ada di data training")
            return encoder.transform([value])[0]

        state_encoded = safe_encode(encoders["State_Name"], state, "State")
        crop_type_encoded = safe_encode(encoders["Crop_Type"], crop_type, "Crop Type")
        crop_encoded = safe_encode(encoders["Crop"], crop, "Crop")

        # Create input array (URUTAN SUDAH BENAR)
        input_data = np.array([[
            float(N), float(P), float(K), float(pH),
            float(rainfall), float(temperature), float(area),
            state_encoded, crop_type_encoded, crop_encoded
        ]])

        # Scale
        input_scaled = scaler.transform(input_data)

        # Predict
        prediction = model.predict(input_scaled)[0]

        return jsonify({
            "prediction": float(prediction),
            "unit": "ton/ha"
        })

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = os.environ.get("PORT", 5001)
    print(f"ML Service running on http://localhost:{port}")
    app.run(debug=False, port=int(port))
