import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found. check your .env file.")
client=genai.Client()
chat=client.chats.create(model="gemini-3.5-flash")
print("Gemini chatbot is ready! Type 'exit' to quit.\n")
while True:
    user_input=input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower()=="exit":
        print("Byeee!")
        break
    try:
        response=chat.send_message(user_input)
        print(f"\nGemini: {response.text}\n")
    except Exception as e:
        print(f"\n[Error communicating with gemini]: {e}\n")
    