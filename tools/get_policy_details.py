import json

def get_policy_details():

    with open(
        "data/policy_metadata.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)