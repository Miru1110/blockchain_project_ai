from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

risk_collection = db["risk_scores"]
alerts_collection = db["alerts"]


def generate_alerts():
    high_risk_transactions = risk_collection.find({"risk_score": {"$gte": 70}})

    for tx in high_risk_transactions:
        alert = {
            "sender": tx["sender"],
            "receiver": tx["receiver"],
            "amount": tx["amount"],
            "risk_score": tx["risk_score"],
            "status": "HIGH RISK"
        }

        alerts_collection.insert_one(alert)

    print("Alerts generated successfully.")


if __name__ == "__main__":
    generate_alerts()
