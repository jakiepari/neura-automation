import os
import time
import random
import json
from web3 import Web3, Account
from eth_account.messages import encode_defunct

# Configuration
RPC_URL = "https://testnet.rpc.neuraprotocol.io/"
CHAIN_ID = 267
EXPLORER_URL = "https://testnet-blockscout.infra.neuraprotocol.io/"

# Initialize Web3
w3 = Web3(Web3.HTTPProvider(RPC_URL))

def log(msg, emoji="📝"):
    timestamp = time.strftime("%H:%M:%S")
    print(f"[{timestamp}] {emoji} {msg}")

def get_balance(address):
    balance_wei = w3.eth.get_balance(address)
    return w3.from_wei(balance_wei, 'ether')

def send_transaction(private_key, to_address, amount_ether):
    account = Account.from_key(private_key)
    nonce = w3.eth.get_transaction_count(account.address)
    
    gas_price = w3.eth.gas_price
    tx = {
        'nonce': nonce,
        'to': to_address,
        'value': w3.to_wei(amount_ether, 'ether'),
        'gas': 21000,
        'gasPrice': gas_price,
        'chainId': CHAIN_ID
    }
    
    signed_tx = w3.eth.account.sign_transaction(tx, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
    return tx_hash.hex()

def main():
    # Load private key from environment variable
    private_key = os.getenv("NEURA_PRIVATE_KEY")
    if not private_key:
        log("NEURA_PRIVATE_KEY not found in environment variables!", "❌")
        return

    account = Account.from_key(private_key)
    address = account.address
    log(f"Starting automation for address: {address}", "🚀")

    while True:
        try:
            balance = get_balance(address)
            log(f"Current balance: {balance} ANKR", "💰")

            if balance < 0.1:
                log("Balance low! Please claim from faucet: https://neuraverse.neuraprotocol.io/?section=faucet", "⚠️")
                # In a real scenario, we might try to automate faucet if API is available
                # For now, we wait or notify
            
            # Perform a self-transfer or transfer to a random address to generate activity
            # This is a simple example of 'doing something' on the network
            target_address = address # Self-transfer for safety in this example
            amount = 0.001 + (random.random() * 0.009) # Random small amount
            
            log(f"Sending {amount:.4f} ANKR to {target_address[:10]}...", "📤")
            tx_hash = send_transaction(private_key, target_address, amount)
            log(f"Transaction sent! Hash: {tx_hash}", "✅")
            log(f"View on explorer: {EXPLORER_URL}tx/{tx_hash}", "🔗")

            # Wait for a random interval (e.g., 1-5 minutes)
            wait_time = random.randint(60, 300)
            log(f"Waiting for {wait_time} seconds before next action...", "⏳")
            time.sleep(wait_time)

        except Exception as e:
            log(f"An error occurred: {e}", "❌")
            time.sleep(60)

if __name__ == "__main__":
    main()
