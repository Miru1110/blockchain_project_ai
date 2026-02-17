import pandas as pd
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["fraud_detection"]
collection = db["historic_transactions"]

df = pd.read_csv("external_data/datasets/Eth_Txs.csv")

collection.insert_many(df.to_dict("records"))

print("Historic data inserted successfully.")
