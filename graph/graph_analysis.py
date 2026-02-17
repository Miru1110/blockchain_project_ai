from pymongo import MongoClient
from collections import defaultdict

client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

transactions = db["transactions"]
ml_risk_scores = db["ml_risk_scores"]


def build_graph():
    txs = list(transactions.find({}, {"_id": 0}))
    degree = defaultdict(int)
    weighted_degree = defaultdict(float)

    for tx in txs:
        sender = tx["sender"]
        receiver = tx["receiver"]
        amount = float(tx["amount"])

        degree[sender] += 1
        degree[receiver] += 1

        weighted_degree[sender] += amount
        weighted_degree[receiver] += amount

    return degree, weighted_degree


def top_central_wallets(limit=5):
    degree, weighted = build_graph()

    ranking = []

    for wallet in degree:
        ranking.append({
            "wallet": wallet,
            "degree": degree[wallet],
            "total_volume": round(weighted[wallet], 2)
        })

    ranking.sort(key=lambda x: x["degree"], reverse=True)

    return ranking[:limit]


def suspicious_hubs(limit=5):
    risks = list(ml_risk_scores.find({"ml_prediction": 1}, {"_id": 0}))
    fraud_wallets = [r["receiver"] for r in risks]

    degree, _ = build_graph()

    hubs = []

    for wallet in fraud_wallets:
        hubs.append({
            "wallet": wallet,
            "degree": degree.get(wallet, 0)
        })

    hubs.sort(key=lambda x: x["degree"], reverse=True)

    return hubs[:limit]
