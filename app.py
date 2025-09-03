import os
from dotenv import load_dotenv   # NEW: load .env
from groq import Groq

# Load variables from .env
load_dotenv()

# Create client with the key from .env
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=200,
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    user_q = input("Your prompt: ")
    print("\nAssistant:\n" + ask(user_q))
