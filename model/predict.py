import json
from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "car_price_model.pkl"
METADATA_PATH = BASE_DIR / "metadata.json"

model = joblib.load(MODEL_PATH)

with open(METADATA_PATH, "r") as f:
    metadata = json.load(f)


def get_metadata() -> dict:
    return metadata


def inference(data) -> float:
    prediction = model.predict(data)[0]
    return float(max(0.0, prediction))