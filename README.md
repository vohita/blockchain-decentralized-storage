# Decentralized File Storage Using Blockchain & IPFS

A Django-based web application for secure, decentralized file storage leveraging **Blockchain (Ethereum)**, **IPFS**, and **AES encryption**.

## Features

- **User Registration & Login** — credentials stored on Ethereum blockchain
- **File Upload** — files split into encrypted chunks and stored on IPFS
- **File Download** — chunks retrieved from IPFS, decrypted, and reassembled
- **View Blocks** — inspect block names and hash codes for uploaded files
- **AES-CTR Encryption** — files encrypted with PBKDF2-derived keys before IPFS upload

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django (Python) |
| Blockchain | Ethereum via Web3.py + Truffle/Ganache |
| Decentralized Storage | IPFS (ipfsapi) |
| Encryption | AES-CTR (pyaes + pbkdf2) |
| Smart Contract | Solidity |

## Prerequisites

- Python 3.8+
- Node.js & npm
- [Ganache](https://trufflesuite.com/ganache/) (local Ethereum blockchain)
- [Truffle](https://trufflesuite.com/) (smart contract deployment)
- [IPFS Desktop](https://docs.ipfs.tech/install/ipfs-desktop/) or IPFS CLI

## Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/blockchain-decentralized-storage.git
cd blockchain-decentralized-storage
```

### 2. Create & Activate Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Ganache (Local Blockchain)

- Open Ganache and start a workspace on port **9545**
- Or via CLI: `ganache-cli --port 9545`

### 5. Deploy Smart Contract

```bash
npm install -g truffle
truffle compile
truffle migrate --network development
```

Copy the deployed contract address and ABI (`Decentralized.json`) into the project root.

Update `CONTRACT_ADDRESS` in `blockchain_project/settings.py` (or set environment variable).

### 6. Start IPFS Daemon

```bash
ipfs init       # only first time
ipfs daemon
```

### 7. Run Django Migrations & Server

```bash
python manage.py migrate
python manage.py runserver
```

Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Environment Variables

You can override defaults using environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `BLOCKCHAIN_ADDRESS` | `http://127.0.0.1:9545` | Ganache RPC URL |
| `CONTRACT_ADDRESS` | *(set in settings.py)* | Deployed contract address |
| `IPFS_HOST` | `http://127.0.0.1` | IPFS API host |
| `IPFS_PORT` | `5001` | IPFS API port |

## Project Structure

```
blockchain-decentralized-storage/
├── blockchain_project/        # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── DecentralizedApp/          # Main Django app
│   ├── views.py               # All business logic
│   ├── urls.py                # URL routing
│   ├── templates/             # HTML templates
│   └── static/                # Static files
├── contracts/
│   └── Decentralized.sol      # Ethereum smart contract
├── manage.py
├── requirements.txt
└── README.md
```

## How It Works

1. **Register** — User details saved to blockchain via `addClientData()`
2. **Upload** — File split into chunks → AES encrypted → stored on IPFS → hash + metadata saved to blockchain
3. **Download** — Hashes fetched from blockchain → chunks retrieved from IPFS → decrypted → file assembled
4. **View Blocks** — Displays chunk names and IPFS hash codes per file

## License

This project was developed as part of academic coursework (IOMP Batch 05).
