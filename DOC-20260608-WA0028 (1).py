import json
import os
import datetime
import hashlib

DB_FILE = "visionguard_ledger.json"

# Blockchain-backed Integrity & AI Risk Logic
def generate_block_hash(data_string):
    return hashlib.sha256(data_string.encode()).hexdigest()

def analyze_vision_risk(amount, risk_score):
    # Threshold logic for cost-sensitive security assessment
    if amount > 50000 or risk_score > 7:
        return "DENIED - High Risk Transaction Detected"
    return "APPROVED - Transaction Validated"

def load_vision_ledger():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f: return json.load(f)
        except: return {"vision_ledger": []}
    return {"vision_ledger": []}

def main():
    print("--- VisionGuard: Blockchain-Finance Security Framework ---")
    
    # 1. Strict Input Sequence
    analyst_id = input("Analyst ID: ")
    wallet_id = input("Wallet/Account Address: ")
    amount = float(input("Transaction Amount: "))
    asset_type = input("Asset Type (BTC/ETH/USD): ")
    risk_score = int(input("Risk Assessment Score (1-10): "))
    
    # 2. Blockchain & AI Security Processing
    status = analyze_vision_risk(amount, risk_score)
    tx_data = f"{wallet_id}{amount}{datetime.datetime.now()}"
    tx_hash = generate_block_hash(tx_data)
    
    print(f"\n--- VisionGuard Analysis Result ---")
    print(f"Outcome: {status}")
    print(f"Generated Block Hash: {tx_hash[:20]}...")

    # 3. Database Persistence
    ledger = load_vision_ledger()
    entry = {
        "timestamp": str(datetime.datetime.now()),
        "analyst": analyst_id,
        "wallet": wallet_id,
        "amount": amount,
        "asset": asset_type,
        "status": status,
        "hash": tx_hash[:20]
    }
    ledger["vision_ledger"].append(entry)
    
    with open(DB_FILE, "w") as f: 
        json.dump(ledger, f, indent=4)
    print("\n✅ VisionGuard ledger updated securely.")

    # 4. Fetch History
    if input("Fetch full vision audit chain? (Yes/No): ").strip().lower() == 'yes':
        print("\n--- VisionGuard Blockchain Audit Log ---")
        for log in ledger["vision_ledger"]:
            print(f"[{log['hash']}] {log['asset']} | {log['amount']} | Status: {log['status']}")

if __name__ == "__main__":
    main()
