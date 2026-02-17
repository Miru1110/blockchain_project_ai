from storage.mongo_client import transactions_collection

def save_transaction(tx_data: dict):
    result = transactions_collection.insert_one(tx_data)
    print(f"Transaction saved with _id: {result.inserted_id}")
