from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

# -----------------------------
# LOAD MODELS
# -----------------------------
BASE_DIR = os.path.dirname(__file__)
MODEL_DIR = os.path.join(BASE_DIR, "..", "save_model")

models = {
    "rf": joblib.load(os.path.join(MODEL_DIR, "rf_model.pkl")),
    "logistic": joblib.load(os.path.join(MODEL_DIR, "logistic_model.pkl")),
    "gb": joblib.load(os.path.join(MODEL_DIR, "gb_model.pkl")),
    "mlp": joblib.load(os.path.join(MODEL_DIR, "mlp_model.pkl"))
}

# -----------------------------
# REQUIRED FEATURES
# -----------------------------
required_fields = [
    "machine_type",
    "vibration_rms",
    "temperature_motor",
    "current_phase_avg",
    "pressure_level",
    "rpm",
    "operating_mode",
    "hours_since_maintenance",
    "ambient_temp"
]

# -----------------------------
# HOME ROUTE
# -----------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "API Maintenance Prédictive OK",
        "models_available": list(models.keys())
    })

# -----------------------------
# PREDICT ROUTE
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Aucune donnée envoyée"}), 400

        # -----------------------------
        # VALIDATION
        # -----------------------------
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Champ manquant : {field}"}), 400

        # -----------------------------
        # MODEL CHOICE
        # -----------------------------
        model_name = data.get("model", "rf")

        if model_name not in models:
            return jsonify({
                "error": f"Modèle inconnu. Choix possibles: {list(models.keys())}"
            }), 400

        model = models[model_name]

        # Retirer la clé model
        data.pop("model", None)

        # -----------------------------
        # PREDICTION
        # -----------------------------
        df = pd.DataFrame([data])

        prediction = model.predict(df)[0]
        proba = model.predict_proba(df)[0][1]

        # -----------------------------
        # INTERPRETATION METIER
        # -----------------------------
        if proba > 0.7:
            risk_level = "high"
            interpretation = "Risque élevé de panne"
            recommendation = "Intervention immédiate recommandée"
        elif proba > 0.4:
            risk_level = "medium"
            interpretation = "Risque modéré de panne"
            recommendation = "Surveillance accrue recommandée"
        else:
            risk_level = "low"
            interpretation = "Risque faible"
            recommendation = "Fonctionnement normal"

        # -----------------------------
        # RESPONSE
        # -----------------------------
        return jsonify({
            "model_used": model_name,
            "prediction": int(prediction),
            "probability": round(float(proba), 4),
            "risk_level": risk_level,
            "interpretation": interpretation,
            "recommendation": recommendation
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -----------------------------
# RUN SERVER
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)