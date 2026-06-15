"""Flask web application for maternal health risk prediction."""

import json
from pathlib import Path

import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "model.joblib"
METRICS_PATH = ROOT / "models" / "metrics.json"

RISK_LABELS = {
    1: "Low Risk",
    2: "Mid Risk",
    3: "High Risk",
}

RISK_COLORS = {
    1: "#10b981",
    2: "#f59e0b",
    3: "#ef4444",
}

app = Flask(__name__)
model = joblib.load(MODEL_PATH)
metrics = json.loads(METRICS_PATH.read_text())


def score_to_risk(score: float) -> tuple[int, str, str]:
    if score < 1.5:
        level = 1
    elif score < 2.5:
        level = 2
    else:
        level = 3
    return level, RISK_LABELS[level], RISK_COLORS[level]


@app.route("/")
def index():
    return render_template("index.html", metrics=metrics)


@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)

    try:
        features = [
            float(data["age"]),
            float(data["systolic_bp"]),
            float(data["diastolic_bp"]),
            float(data["blood_sugar"]),
            float(data["body_temp"]),
            float(data["heart_rate"]),
        ]
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid input values."}), 400

    prediction = float(np.round(model.predict([features])[0], 2))
    level, label, color = score_to_risk(prediction)

    return jsonify(
        {
            "prediction": prediction,
            "risk_level": level,
            "risk_label": label,
            "risk_color": color,
            "confidence_note": (
                "Score closer to 1.0 indicates lower risk; "
                "closer to 3.0 indicates higher risk."
            ),
        }
    )


@app.route("/api/metrics")
def get_metrics():
    return jsonify(metrics)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
