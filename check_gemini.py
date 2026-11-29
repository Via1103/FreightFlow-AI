
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents='Extract the order_id from this text: "Order ID: ORD105". Return JSON only.',
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        temperature=0.1
    )
)

print(response.text)
