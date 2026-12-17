import logging
import joblib
import pandas as pd

from pathlib import Path
from fastapi import FastAPI, HTTPException
from app.schemas import PatientData, PredictionResponse

app = FastAPI(
    title="Diabetes Prediction API",
    version="1.0.0"
)

MODEL_NAME = "Random Forest"

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "random_forest.joblib"
)

try:
    model = joblib.load(MODEL_PATH)

except Exception:
    logging.exception("Failed to load model")
    model = None


@app.get("/")
def home():
    return {
        "message": "Welcome to the Diabetes Prediction API"
    }


@app.get("/health")
def health():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model unavailable"
        )

    return {
        "status": "healthy",
        "model_loaded": True
    }


@app.get("/model")
def model_info():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model unavailable"
        )

    return {
        "model_name": MODEL_NAME,
        "algorithm": "Random Forest Classifier",
        "accuracy": 1.0,
        "precision": 1.0,
        "recall": 1.0,
        "preprocessing": "Min-Max Scaling",
        "training_balancing": "SMOTE",
        "features": model.feature_names_in_.tolist()
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(patient: PatientData):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model unavailable"
        )

    try:
        patient_df = pd.DataFrame(
            [patient.model_dump()],
            columns=model.feature_names_in_
        )

        prediction = int(model.predict(patient_df)[0])

        return {
            "model_name": MODEL_NAME,
            "predicted_class": prediction,
            "prediction": (
                "Diabetic" if prediction == 1
                else "Non-diabetic"
            )
        }

    except Exception:
        logging.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )