# Neura Automation Script

This repository contains a simple Python script to automate transactions on the **Neura Testnet**.

## Network Information

- **Network Name**: Neura Testnet
- **RPC URL**: `https://testnet.rpc.neuraprotocol.io/`
- **Chain ID**: `267`
- **Currency Symbol**: `ANKR`
- **Block Explorer**: [Neura Explorer](https://testnet-blockscout.infra.neuraprotocol.io/)

## Prerequisites

- Python 3.x
- `web3.py` library

Install dependencies:
```bash
pip install web3
```

## Usage

1. Set your private key as an environment variable:
   ```bash
   export NEURA_PRIVATE_KEY="your_private_key_here"
   ```

2. Run the script:
   ```bash
   python neura_auto.py
   ```

## Faucet

To get test tokens (tANKR), visit the [Neura Faucet](https://neuraverse.neuraprotocol.io/?section=faucet).
Note: You need to earn 50 Neura Points through activity to claim tokens.

## Disclaimer

This script is for educational and testing purposes on the testnet only. Use at your own risk.
