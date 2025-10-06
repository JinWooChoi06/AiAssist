import os
from dotenv import load_dotenv
from google import genai
import sys

load_dotenv()
my_key = os.environ.get("GEMINI_API_KEY")
my_model = "gemini-2.0-flash-001"
client = genai.Client(api_key=my_key)
user_prompt = sys.argv[1]

from google.genai import types
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

if sys.argv[1]:
    response = client.models.generate_content(model=my_model, contents=messages)
else:
    print("An error occurred. Exiting with code 1.")
    sys.exit(1)
print(response.text)
print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
print("Response tokens: ", response.usage_metadata.candidates_token_count)