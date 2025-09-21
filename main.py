from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get the API key from the environment
api_key = os.getenv("OPENAI_API_KEY")
# Create client (reads API key from OPENAI_API_KEY in your environment)
client = OpenAI(api_key=api_key)

def chat_with_gpt(prompt: str) -> str:
    """
    Send a user message to GPT and return the response.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",   # You can also use "gpt-4o" or "gpt-3.5-turbo"
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("🤖 Chatbot is running! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Goodbye 👋")
            break
        reply = chat_with_gpt(user_input)
        print("Bot:", reply)
