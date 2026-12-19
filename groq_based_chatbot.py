from groq import Groq   
from dotenv import load_dotenv
import os
load_dotenv()#used to access api keys from .env file
api_key = os.getenv("GROQ_API_KEY")
#api key validation
if not api_key:
    raise ValueError("Please set the GROQ_API_KEY in the environment variables.")
#client 
client = Groq(api_key=api_key)
#response from the groq
response = client.chat.completions.create(
    model = "openai/gpt-oss-20b",
    messages = [{"role": "user", 
    "content": "Who is Revanth Reddy"}])
print(response.choices[0].message.content)