from ollama import chat


def ask_qwen(context, question):

    prompt = f"""
You are a financial document analyst.

Use ONLY the provided context.

Be numerically accurate.

If the answer is unavailable,
say:
"I could not find that information."

Context:
{context}

Question:
{question}
"""

    response = chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]