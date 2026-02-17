from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URI)

db = client["blockchain_fraud_detection"]  # ✅ MATCH ACTUAL DB
transactions_collection = db["transactions"]

print("Mongo connected")
print("DB:", db.name)
print("Collection:", transactions_collection.name)
