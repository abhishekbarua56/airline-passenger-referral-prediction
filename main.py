
import os
import sys
import json
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel, Field

# Set project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

# Load preprocessing module
import preprocessing

# Load trained model and configuration
model = joblib.load(
    os.path.join(BASE_DIR, "airline_referral_pipeline.joblib")
)

with open(
    os.path.join(BASE_DIR, "model_config.json"), "r"
) as file:
    model_config = json.load(file)

threshold = model_config["classification_threshold"]

# Define API
app = FastAPI(
    title="Airline Passenger Referral Prediction API",
    description="Predict whether a passenger will recommend an airline.",
    version="1.0.0"
)

# Input data schema
# Input data schema with rating validation
class PassengerInput(BaseModel):
    airline: str
    overall: float = Field(ge=1, le=10)
    traveller_type: str
    cabin: str
    seat_comfort: float = Field(ge=1, le=5)
    cabin_service: float = Field(ge=1, le=5)
    food_bev: float = Field(ge=1, le=5)
    entertainment: float = Field(ge=1, le=5)
    ground_service: float = Field(ge=1, le=5)
    value_for_money: float = Field(ge=1, le=5)
    customer_review: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Airline Passenger Referral Prediction API is running",
        "status": "success"
    }


# Prediction endpoint
@app.post("/predict")
def predict_referral(data: PassengerInput):

    # Convert input into DataFrame
    input_df = pd.DataFrame([{
        "airline": data.airline,
        "overall": data.overall,
        "traveller_type": data.traveller_type,
        "cabin": data.cabin,
        "seat_comfort": data.seat_comfort,
        "cabin_service": data.cabin_service,
        "food_bev": data.food_bev,
        "entertainment": data.entertainment,
        "ground_service": data.ground_service,
        "value_for_money": data.value_for_money,
        "customer_review_final": preprocessing.clean_passenger_review(
            data.customer_review
        )
    }])

    # Generate prediction probability
    probabilities = model.predict_proba(input_df)[0]

    positive_index = list(model.classes_).index(1)
    probability = float(probabilities[positive_index])

    # Apply classification threshold
    prediction = int(probability >= threshold)

    return {
        "prediction": prediction,
        "result": (
            "Recommended" if prediction == 1
            else "Not Recommended"
        ),
        "probability": round(probability, 4),
        "probability_percentage": round(probability * 100, 2),
        "classification_threshold": threshold
    }
