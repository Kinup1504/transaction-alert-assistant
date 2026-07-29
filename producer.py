import json
import time
import random
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

sample_transactions = [
    {"account_id": "ACC1001", "amount": 250.00, "type": "domestic_transfer", "destination": "US"},
    {"account_id": "ACC1002", "amount": 15000.00, "type": "wire_transfer", "destination": "Nigeria"},
    {"account_id": "ACC1003", "amount": 9800.00, "type": "cash_deposit", "destination": "US"},
    {"account_id": "ACC1004", "amount": 45.00, "type": "card_purchase", "destination": "US"},
    {"account_id": "ACC1001", "amount": 4800.00, "type": "domestic_transfer", "destination": "US"},
    {"account_id": "ACC1005", "amount": 60000.00, "type": "wire_transfer", "destination": "US"},
    {"account_id": "ACC1002", "amount": 3000.00, "type": "domestic_transfer", "destination": "US"},
]

for txn in sample_transactions:
    txn["timestamp"] = time.time()
    producer.send("transactions", value=txn)
    print(f"Sent: {txn}")
    time.sleep(1)  # simulate events arriving over time

producer.flush()
print("All transactions sent.")