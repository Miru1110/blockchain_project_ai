from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

blockchain_collection = db["transactions"]
historic_collection = db["historic_transactions"]
