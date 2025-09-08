import requests
import os

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

def search_web(query, num_results=5):
    if not SERPAPI_API_KEY:
        raise ValueError("Missing SERPAPI_API_KEY in environment variables.")
    
    url = f"https://serpapi.com/search.json?q={query}&num={num_results}&api_key={SERPAPI_API_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        return []
    results = response.json().get("organic_results", [])
    return results[:num_results]
