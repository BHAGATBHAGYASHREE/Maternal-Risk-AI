"""Train and persist the maternal health risk linear regression model."""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "Maternal Health Risk Data Set.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "model.joblib"
METRICS_PATH = MODEL_DIR / "metrics.json"

FEATURES = [
    "Age",
    "SystolicBP",
    "DiastolicBP",
    "BS",
    "BodyTemp",
    "HeartRate",
]

RISK_LABELS = {
    1: "Low Risk",
    2: "Mid Risk",
    3: "High Risk",
}


def load_data() -> tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(DATA_PATH)
    df["RiskLevel"] = df["RiskLevel"].map(
        {"low risk": 1, "mid risk": 2, "high risk": 3}
    )
    x = df[FEATURES]
    y = df["RiskLevel"]
    return x, y


def train() -> None:
    x, y = load_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, train_size=0.7, random_state=42
    )

    model = LinearRegression()
    model.fit(x_train, y_train)

    train_pred = model.predict(x_train)
    test_pred = model.predict(x_test)

    coefficients = [
        {
            "feature": feature,
            "coefficient": round(float(coef), 4),
        }
        for feature, coef in zip(FEATURES, model.coef_, strict=True)
    ]
    coefficients.sort(key=lambda item: abs(item["coefficient"]), reverse=True)

    risk_counts = y.value_counts().sort_index()
    risk_distribution = [
        {
            "level": RISK_LABELS[level],
            "count": int(count),
            "percentage": round(count / len(y) * 100, 1),
        }
        for level, count in risk_counts.items()
    ]

    metrics = {
        "train_r2": round(float(r2_score(y_train, train_pred)), 3),
        "test_r2": round(float(r2_score(y_test, test_pred)), 3),
        "train_mse": round(float(mean_squared_error(y_train, train_pred)), 3),
        "test_mse": round(float(mean_squared_error(y_test, test_pred)), 3),
        "samples": len(y),
        "features": FEATURES,
        "coefficients": coefficients,
        "risk_distribution": risk_distribution,
        "feature_ranges": {
            feature: {
                "min": float(x[feature].min()),
                "max": float(x[feature].max()),
                "mean": round(float(x[feature].mean()), 2),
            }
            for feature in FEATURES
        },
    }

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2))

    print(f"Model saved to {MODEL_PATH}")
    print(f"Metrics saved to {METRICS_PATH}")
    print(f"Train R²: {metrics['train_r2']:.1%}")
    print(f"Test R²:  {metrics['test_r2']:.1%}")


if __name__ == "__main__":
    train()
