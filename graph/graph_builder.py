from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["blockchain_fraud"]

transactions_collection = db["transactions"]
graph_collection = db["transaction_graph"]


def build_graph():
    transactions = transactions_collection.find()

    for tx in transactions:
        edge = {
            "from": tx["sender"],
            "to": tx["receiver"],
            "amount": tx["amount"]
        }

        graph_collection.insert_one(edge)

    print("Graph edges created successfully.")


if __name__ == "__main__":
    build_graph()
