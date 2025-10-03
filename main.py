from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import lib

app = FastAPI()
model = joblib.load("earthquake_model.pkl")
if model:
    print("Model loaded successfully.")
else:
    print("Failed to load the model.")


class EarthquakeData(BaseModel):
    Latitude: float
    Longitude: float


class LocationData(BaseModel):
    locationName: str


@app.get("/")
def read_root():
    return {"message": "Welcome to the Earthquake Prediction API"}


@app.post("/predict")
def predict_earthquake(data: LocationData):
    try:
        lat, lon = lib.get_coordinates(data.locationName)
    except ValueError as e:
        return {"error": str(e)}

    input_data = np.array([[lat, lon]]).astype(float)
    prediction = model.predict(input_data)[0]
    return {"predicted_magnitude": float(prediction)}
