import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is IDV (insurer depriciated value) in motor insurance?"
        }
    ]
)

print(response["message"]["content"])