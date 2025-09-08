import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_summary(contents, topic):
    if not openai.api_key:
        raise ValueError("Missing OPENAI_API_KEY in environment variables.")
    
    prompt = f"""
    You are an expert research assistant. Summarize the following extracted content about "{topic}" 
    into a concise, structured summary with key points and cite sources.

    Content:
    {contents}

    Summary:
    """
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.3,
    )
    return response.choices[0].message.content
