from fastapi import FastAPI
import pandas as pd
import joblib
from pathlib import Path
from fastapi import HTTPException
from pydantic import BaseModel
from typing import Any

app = FastAPI(
    title = "House Price Prediction API",
    description = "Predict house prices using Machine Learning",
    version = "1.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent


MODEL_PATH = BASE_DIR / "models" / "house_price_model.pkl"

saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
feature_columns = saved_data["feature_columns"]



@app.get("/")
def home():
    return {
        "message": "House Price Prediction API is running!"
    }



@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }

class HousePredictionRequest(BaseModel):
    features: dict[str, Any]


@app.get("/features")
def get_features():
    return {
        "required_features": feature_columns
    }


@app.post("/predict")
def predict_price(data: HousePredictionRequest):

    # Convert incoming JSON into a DataFrame
    input_data = pd.DataFrame([data.features])

    # Check for missing features
    missing_columns = [
        col for col in feature_columns
        if col not in input_data.columns
    ]

    # Check for unexpected features
    extra_columns = [
        col for col in input_data.columns
        if col not in feature_columns
    ]

    if missing_columns or extra_columns:
        raise HTTPException(
            status_code=422,
            detail={
                "missing_columns": missing_columns,
                "extra_columns": extra_columns
            }
        )

    # Arrange columns in the original training order
    input_data = input_data[feature_columns]

    # Generate prediction
    prediction = model.predict(input_data)

    return {
        "predicted_price": round(float(prediction[0]), 2)
    }