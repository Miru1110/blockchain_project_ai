from pymongo import MongoClient
from ai_engine.risk_scoring import calculate_ml_risk

client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

transactions = db["transactions"]
ml_risk_scores = db["ml_risk_scores"]


def watch_transactions():
    with transactions.watch() as stream:
        print("Listening for new transactions...")

        for change in stream:
            if change["operationType"] == "insert":
                new_tx = change["fullDocument"]

                risk_result = calculate_ml_risk(new_tx)

                ml_risk_scores.insert_one(risk_result)

                print("New transaction scored.")
