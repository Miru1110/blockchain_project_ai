from pymongo import MongoClient
import pandas as pd
import joblib
import os

from features.feature_engineering import generate_features


# -----------------------------
# MongoDB Connection
# -----------------------------
client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

blockchain_collection = db["transactions"]
ml_risk_collection = db["ml_risk_scores"]


# -----------------------------
# Load Trained ML Model
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "ai_engine", "model.pkl")
model = joblib.load(model_path)


# ==========================================================
# 🔥 NEW FUNCTION (For Real-Time Listener Support)
# ==========================================================
def calculate_ml_risk(tx):
    """
    Predict ML fraud risk for a single transaction
    (Used by real-time listener)
    """

    df = pd.DataFrame([tx])

    # Use same feature engineering logic
    X = generate_features(df)

    prediction = model.predict(X)[0]

    try:
        probability = model.predict_proba(X)[0][1]
    except:
        probability = None

    return {
        "sender": tx["sender"],
        "receiver": tx["receiver"],
        "amount": tx["amount"],
        "ml_prediction": int(prediction),
        "fraud_probability": float(probability) if probability is not None else None
    }


# ==========================================================
# EXISTING FUNCTION (UNCHANGED LOGIC)
# ==========================================================
def run_risk_scoring():

    transactions = list(blockchain_collection.find({}, {"_id": 0}))

    if not transactions:
        print("No transactions found.")
        return

    df = pd.DataFrame(transactions)

    # Generate features using existing logic
    X = generate_features(df)

    # ML Prediction
    predictions = model.predict(X)

    # Optional: get probability if model supports it
    try:
        probabilities = model.predict_proba(X)[:, 1]
    except:
        probabilities = [None] * len(predictions)

    # Store ML Results
    for tx, pred, prob in zip(transactions, predictions, probabilities):

        result = {
            "sender": tx["sender"],
            "receiver": tx["receiver"],
            "amount": tx["amount"],
            "ml_prediction": int(pred),
            "fraud_probability": float(prob) if prob is not None else None
        }

        ml_risk_collection.insert_one(result)

    print("ML risk scoring completed.")


# -----------------------------
# ENTRY POINT
# -----------------------------
if __name__ == "__main__":
    run_risk_scoring()
