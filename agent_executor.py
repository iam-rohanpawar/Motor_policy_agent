import ollama
from tools.explain_clause import explain_clause
from tools.search_policy import search_policy
from tools.get_policy_details import get_policy_details

question = input("Ask: ")

is_explanation = any(
    phrase in question.lower()
    for phrase in [
        "explain",
        "what does",
        "meaning of",
        "what is meant by"
    ]
)

tool_outputs = []

if is_explanation:

    clauses = search_policy(question)

    clause_text = "\n".join(clauses)

    explanation = explain_clause(
        clause_text
    )

    print("\nEXPLANATION:\n")

    print(explanation)

    exit()

# Tool 1
if any(word in question.lower() for word in [
    "idv",
    "ncb",
    "addon",
    "add-on"
]):
    details = get_policy_details()

    tool_outputs.append(
        f"""
Policy Details:

{details}
"""
    )

# Tool 2
policy_results = search_policy(question)

tool_outputs.append(
    f"""
Policy Search Results:

{policy_results}
"""
)

context = "\n".join(tool_outputs)

prompt = f"""
You are a motor insurance policy expert.

Question:
{question}

Tool Results:
{context}

Use only the provided information.

Answer clearly and simply.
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

print("\nANSWER:\n")
print(response["message"]["content"])