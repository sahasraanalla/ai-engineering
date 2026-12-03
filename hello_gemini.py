import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
client=genai.Client()
response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what a token is in an LLM using a 2-sentense analogy"
)
print("\nGemini says:")
print(response.text)
