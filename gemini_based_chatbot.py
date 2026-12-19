
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Validate API key
if not api_key:
    raise ValueError(
        "Please set GEMINI_API_KEY in your .env file."
    )

# Create client
client = genai.Client(api_key=api_key)

# Generate response
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Who is Revanth Reddy, Telangana?"
)

# Display response
print(response.text)
