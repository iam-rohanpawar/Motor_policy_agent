import ollama

def evaluate_claim(
    scenario,
    policy_context
):

    prompt = f"""
You are a motor insurance expert.

Policy Information:

{policy_context}

Customer Scenario:

{scenario}

Based only on the policy information:

1. Is it likely covered?
2. Why?
3. Mention any uncertainty.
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

    return response["message"]["content"]