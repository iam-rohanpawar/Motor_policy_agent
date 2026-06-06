import ollama
import json

def extract_policy_details():

    with open(
        "data/experiment.txt",
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    prompt = f"""
Extract the following fields.

Return JSON only.

Fields:

- insurer
- policy_number
- vehicle_number
- idv
- ncb
- addons

Policy:

{text[:10000]}
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    response_text = response["message"]["content"]

    response_text = response_text.replace("```json", "")
    response_text = response_text.replace("```", "")
    response_text = response_text.strip()

    return response_text