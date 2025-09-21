import os
import requests
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# The message you want to send
message = "Tell me a fun fact about space"

# The request to OpenRouter
response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {api_key}",
    },
    json={
        "model": "meta-llama/llama-3.3-70b-instruct:free", # You can change this model
        "messages": [{"role": "user", "content": message}]
    }
)

# Check for a successful response and print the result
if response.status_code == 200:
    data = response.json()
    reply = data['choices'][0]['message']['content']
    print("Chatbot:", reply)
else:
    print(f"Error {response.status_code}: {response.text}")