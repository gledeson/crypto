import os
from dotenv import load_dotenv
import openai

# load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in environment")

openai.api_key = OPENAI_API_KEY

# simple function to query GPT-4.1-mini for crypto questions

def ask_crypto(question: str) -> str:
    """Send a prompt to the OpenAI API and return the response."""
    response = openai.ChatCompletion.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a voice assistant specializing in crypto assets. Answer questions about Bitcoin, decentralization and integration with traditional finance."},
            {"role": "user", "content": question},
        ],
        max_tokens=500,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    # simple CLI interaction
    print("Crypto Voice Assistant (text mode)")
    while True:
        try:
            prompt = input("Ask a crypto question (or 'exit'): ")
            if prompt.lower() in ["exit", "quit"]:
                break
            answer = ask_crypto(prompt)
            print("Assistant:", answer)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print("Error:", e)
