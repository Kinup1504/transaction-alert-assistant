import json
from consumer import analyze_transaction

test_cases = [
    {"account_id": "T1", "amount": 15000, "type": "wire_transfer", "destination": "Nigeria", "expected_severity": "HIGH"},
    {"account_id": "T2", "amount": 45, "type": "card_purchase", "destination": "US", "expected_severity": "LOW"},
    {"account_id": "T3", "amount": 9800, "type": "cash_deposit", "destination": "US", "expected_severity": "MEDIUM"},
    {"account_id": "T4", "amount": 250, "type": "domestic_transfer", "destination": "US", "expected_severity": "LOW"},
    {"account_id": "T5", "amount": 60000, "type": "wire_transfer", "destination": "US", "expected_severity": "HIGH"},
]

results = []
for txn in test_cases:
    txn_input = {k: v for k, v in txn.items() if k != "expected_severity"}
    output = analyze_transaction(txn_input)
    passed = txn["expected_severity"] in output
    results.append({"transaction": txn_input, "expected": txn["expected_severity"], "output": output, "passed": passed})

with open("eval_results.json", "w") as f:
    json.dump(results, f, indent=2)

passed_count = sum(r["passed"] for r in results)
print(f"Passed {passed_count}/{len(results)} test cases. See eval_results.json for details.")