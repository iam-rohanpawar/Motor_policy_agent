import ollama

TOOLS = """
Available tools:

1. get_policy_details
Returns:
- IDV
- NCB
- Addons

2. search_policy
Searches policy text.

Use it for:
- Coverage questions
- Exclusions
- Flood damage
- Rat bite
- Claims

Return ONLY the tool names needed.

Examples:

Question: What is my IDV?
Answer: get_policy_details

Question: Is flood damage covered?
Answer: search_policy

Question: Do I have zero dep and what is my IDV?
Answer: get_policy_details, search_policy
"""

question = input("Ask: ")

prompt = f"""
{TOOLS}

Question:
{question}

Return only tool names.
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

print(response["message"]["content"])