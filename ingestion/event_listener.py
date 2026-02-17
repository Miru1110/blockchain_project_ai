import sys
import os
import json
import time
from web3 import Web3
from storage.transaction_repo import save_transaction


# Allow imports from project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from storage.transaction_repo import save_transaction

GANACHE_URL = "http://127.0.0.1:7545"
CONTRACT_ADDRESS = "0x0161C4DD672FfB7c278615D5f243B147F4113fb9"

w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

if not w3.is_connected():
    print("Web3 not connected")
    exit(1)

with open("artifacts/contracts/TransactionLogger.sol/TransactionLogger.json") as f:
    abi = json.load(f)["abi"]

contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=abi
)

print("Listening for blockchain transactions...")

event_filter = contract.events.TransactionLogged.create_filter(
    from_block="latest"
)

while True:
    for event in event_filter.get_new_entries():
        tx = {
            "sender": event["args"]["sender"],
            "receiver": event["args"]["receiver"],
            "amount": event["args"]["amount"],
            "timestamp": event["args"]["timestamp"],
            "blockNumber": event["blockNumber"],
            "txHash": event["transactionHash"].hex()
        }

        print("New transaction:", tx)
        save_transaction(tx)

    time.sleep(2)
