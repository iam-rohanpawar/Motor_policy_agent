import ollama

def explain_clause(clause):

    prompt = f"""
You are a motor insurance expert.

Explain this clause in simple English.

Keep it short.

Clause:

{clause}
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