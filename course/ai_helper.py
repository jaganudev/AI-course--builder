import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_topic_content(topic):
    """Ask OpenAI to generate content for a given topic."""
    prompt = f"Explain the Python concept: {topic}. Include explanation, keywords, and one example."

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-4o" if you have access
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )

    return response.choices[0].message.content.strip()
