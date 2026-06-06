import ollama

from tools.search_policy import (
    search_policy
)

question = input(
    "Ask a question: "
)

chunks = search_policy(
    question
)

context = "\n\n".join(
    chunks
)

prompt = f"""
You are a motor insurance policy expert.

Answer ONLY from the policy.

Policy Context:

{context}

Question:
{question}

If the answer is not present,
say so.

Cite relevant policy text.
"""

response = ollama.chat(
    model="qwen3:8b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(
    response["message"]["content"]
)
