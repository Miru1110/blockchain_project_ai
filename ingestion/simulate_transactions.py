from web3 import Web3
import json
import time

# --- Configuration ---
GANACHE_URL = "http://127.0.0.1:7545"  # Ganache RPC URL
CONTRACT_ADDRESS = "0x0161C4DD672FfB7c278615D5f243B147F4113fb9"

# MUST be a Ganache-funded private key
SENDER_PRIVATE_KEY = "0xc18a8ce2f89e13c4ceda0f7e110851653a4324956af934e69348d6198f28273c"
RECEIVER_ADDRESS = "0x4F4B6682e24163f5a742da45Ae347C31CccB2D98"

# --- Connect to Web3 ---
w3 = Web3(Web3.HTTPProvider(GANACHE_URL))
if not w3.is_connected():
    raise Exception("Web3 not connected. Make sure Ganache is running on port 7545.")

print("✅ Connected to Ganache")

# --- Load Contract ABI ---
with open("artifacts/contracts/TransactionLogger.sol/TransactionLogger.json") as f:
    abi = json.load(f)["abi"]

contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=abi
)

sender_account = w3.eth.account.from_key(SENDER_PRIVATE_KEY)
sender_address = sender_account.address

balance = w3.eth.get_balance(sender_address)
print(f"Sender balance: {w3.from_wei(balance, 'ether')} ETH")

if balance == 0:
    raise Exception("Sender has 0 ETH. Use a funded Ganache account.")

print(f"Simulating transactions from {sender_address} to {RECEIVER_ADDRESS}...")

# --- Send transactions ---
nonce = w3.eth.get_transaction_count(sender_address)

for i in range(5):  # example: send 5 transactions
    tx = contract.functions.logTransaction(
        Web3.to_checksum_address(RECEIVER_ADDRESS),
        100 + i
    ).build_transaction({
        "from": sender_address,
        "nonce": nonce,
        "chainId": 1337,               # 🔧 REQUIRED
        "gas": 300000,                 # 🔧 reduced to realistic value
        "gasPrice": w3.to_wei("20", "gwei")
    })

    signed_tx = w3.eth.account.sign_transaction(tx, SENDER_PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

    print(f"Transaction {i+1} sent, tx hash: {tx_hash.hex()}")

    nonce += 1                      # 🔧 CRITICAL FIX
    time.sleep(1)

print("All transactions simulated.")
