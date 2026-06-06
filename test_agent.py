import ollama

from tools.search_policy import search_policy

question = input("Ask a question: ")

chunks = search_policy(question)

context = "\n".join(chunks)

prompt = f"""
You are a motor insurance expert.

Answer only from the provided policy.

Policy:
{context}

Question:
{question}

If the answer is not present, say so.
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

print("\nAnswer:\n")
print(response["message"]["content"])