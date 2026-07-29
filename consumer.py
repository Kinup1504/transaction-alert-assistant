import json
from kafka import KafkaConsumer
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from environment

consumer = KafkaConsumer(
    "transactions",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    consumer_timeout_ms=10000  # stop after 10 sec of no new messages
)

def analyze_transaction(txn):
    prompt = f"""You are a real-time transaction monitoring assistant for a bank.
Given this transaction event, produce a short alert.

Transaction:
{json.dumps(txn, indent=2)}

Consider signals like: large amount (over $10,000), wire transfers to
high-risk countries, cash deposits near $10,000 reporting thresholds, and
unusual amounts for a card purchase.

Respond in this exact format:
SEVERITY: <LOW / MEDIUM / HIGH>
ALERT: <one sentence, plain language, as if written for a bank ops analyst>
RECOMMENDED ACTION: <one short phrase, e.g. "No action" / "Manual review" / "Escalate to compliance">
"""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text

print("Listening for transactions...\n")

alert_log = []
for message in consumer:
    txn = message.value
    result = analyze_transaction(txn)
    print(f"--- Transaction: {txn['account_id']} | ${txn['amount']} | {txn['type']} ---")
    print(result)
    print()
    alert_log.append({"transaction": txn, "analysis": result})

# Save all alerts to a file so you have a record (like a mini dashboard log)
with open("alert_log.json", "w") as f:
    json.dump(alert_log, f, indent=2)

print(f"Done. Processed {len(alert_log)} transactions. See alert_log.json for full log.")