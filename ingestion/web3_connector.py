from web3 import Web3
import time

GANACHE_URL = "http://127.0.0.1:7545"  # CHANGE if Ganache shows 8545

w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

for i in range(5):
    if w3.is_connected():
        print("✅ Connected to Ganache")
        break
    print("❌ Connection failed, retrying...")
    time.sleep(3)
else:
    raise Exception("Ganache is not running or wrong RPC URL")
