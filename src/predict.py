from pathlib import Path
import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
# print(BASE_DIR)

MODEL_PATH = BASE_DIR / "Models" / "car_price_model.pkl"
# print(MODEL_PATH)

model = joblib.load(MODEL_PATH)


def predict_price(features):

    df = pd.DataFrame([features])

    prediction = model.predict(df)

    return round(prediction[0], 2)