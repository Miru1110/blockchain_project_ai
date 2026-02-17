import os
import joblib
import pandas as pd
from pymongo import MongoClient
from features.feature_engineering import generate_features

# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["fraud_detection"]

transactions_collection = db["transactions"]
ml_risk_collection = db["ml_risk_scores"]

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

model = joblib.load(model_path)

# Load blockchain transactions
transactions = list(transactions_collection.find({}, {"_id": 0}))

if not transactions:
    print("No blockchain transactions found.")
    exit()

df = pd.DataFrame(transactions)

# Generate features
X = generate_features(df)

# Predict
predictions = model.predict(X)
probabilities = model.predict_proba(X)[:, 1]

# Store results
for tx, pred, prob in zip(transactions, predictions, probabilities):
    result = {
        "sender": tx["sender"],
        "receiver": tx["receiver"],
        "amount": tx["amount"],
        "prediction": int(pred),
        "fraud_probability": float(prob)
    }
    ml_risk_collection.insert_one(result)

print("ML-based risk scoring completed.")
