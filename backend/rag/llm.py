from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_response(context, query):
    prompt = f"""
You are a healthcare assistant.
Use the context below to answer safely.
Add disclaimer if necessary.

Context:
{context}

User Question:
{query}
"""
    completion = client.chat.completions.create(
        model="compound-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content
