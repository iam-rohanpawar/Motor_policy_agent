from tools.extract_policy_details import extract_policy_details

import json

data = extract_policy_details()

# Validation check
try:
    parsed = json.loads(data)
    print("Valid JSON")

    with open(
        "data/policy_metadata.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(parsed, f, indent=4)

    print("Saved metadata")

except Exception as e:
    print("JSON Error:", e)
    print("\nModel returned:\n")
    print(data)