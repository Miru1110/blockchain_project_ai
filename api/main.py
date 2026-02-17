from fastapi import FastAPI
from api.database import db

# Modular imports
from graph.graph_analysis import (
    top_central_wallets,
    suspicious_hubs
)

from xai.explainability import get_feature_importance

from realtime.listener import watch_transactions

app = FastAPI(title="Blockchain Fraud Detection API")

# Collections
transactions = db["transactions"]
ml_risk_scores = db["ml_risk_scores"]
historic_transactions = db["historic_transactions"]
alerts_collection = db["alerts"]



# -----------------------------------
# ROOT
# -----------------------------------
@app.get("/")
def root():
    return {
        "message": "Blockchain Fraud Detection API Running",
        "database": db.name
    }


# -----------------------------------
# DATABASE INFO
# -----------------------------------
@app.get("/database-info")
def database_info():
    return {
        "database": db.name,
        "collections": db.list_collection_names()
    }


# -----------------------------------
# SYSTEM STATS
# -----------------------------------
@app.get("/stats")
def stats():
    return {
        "total_transactions": transactions.count_documents({}),
        "total_ml_scores": ml_risk_scores.count_documents({}),
        "total_historic_records": historic_transactions.count_documents({})
    }


# -----------------------------------
# GET ALL TRANSACTIONS
# -----------------------------------
@app.get("/transactions")
def get_transactions():
    return list(transactions.find({}, {"_id": 0}))


# -----------------------------------
# GET ALL ML RISK SCORES
# -----------------------------------
@app.get("/ml-risk")
def get_ml_risk():
    return list(ml_risk_scores.find({}, {"_id": 0}))


# -----------------------------------
# WALLET ANALYSIS
# -----------------------------------
@app.get("/wallet/{address}")
def wallet_analysis(address: str):

    txs = list(transactions.find(
        {"$or": [{"sender": address}, {"receiver": address}]},
        {"_id": 0}
    ))

    risks = list(ml_risk_scores.find(
        {"$or": [{"sender": address}, {"receiver": address}]},
        {"_id": 0}
    ))

    return {
        "wallet": address,
        "transaction_count": len(txs),
        "transactions": txs,
        "risk_scores": risks
    }


# -----------------------------------
# ADVANCED GRAPH ANALYTICS
# -----------------------------------
@app.get("/top-wallets")
def top_wallets():
    return top_central_wallets()


@app.get("/suspicious-hubs")
def suspicious_wallet_hubs():
    return suspicious_hubs()


# -----------------------------------
# HIGH RISK WALLETS
# -----------------------------------
@app.get("/high-risk-wallets")
def high_risk_wallets():

    risks = list(ml_risk_scores.find({"ml_prediction": 1}, {"_id": 0}))

    wallets = list(set([r["receiver"] for r in risks]))

    return {
        "high_risk_wallets": wallets,
        "count": len(wallets)
    }


# -----------------------------------
# EXPLAINABLE AI (XAI)
# -----------------------------------
@app.get("/model-insights")
def model_insights():
    return get_feature_importance()


# -----------------------------------
# REAL-TIME LISTENER TRIGGER
# -----------------------------------
@app.get("/start-listener")
def start_listener():
    """
    Starts real-time MongoDB change stream listener.
    Requires MongoDB replica set.
    """
    watch_transactions()
    return {"message": "Real-time listener started"}

# -----------------------------------
# GET ALL ALERTS
# -----------------------------------
@app.get("/alerts")
def get_alerts():
    alerts = list(alerts_collection.find({}, {"_id": 0}))
    return alerts


# -----------------------------------
# GET USER ALERTS
# -----------------------------------
@app.get("/user-alerts/{address}")
def get_user_alerts(address: str):
    alerts = list(alerts_collection.find(
        {"$or": [{"sender": address}, {"receiver": address}]},
        {"_id": 0}
    ))
    return alerts

