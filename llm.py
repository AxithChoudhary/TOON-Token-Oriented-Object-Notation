from google.generativeai import GenerativeModel, configure
from google.generativeai import types
from google import genai
from google.genai.types import HttpOptions
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_KEY")

def count_tokens_gemini(prompt:str="Hello, Gemini!", model_name:str="gemini-2.5-pro"):
    # Initialize client (with your API key & project settings)
    client = genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=HttpOptions(api_version="v1")
        )

    # Count tokens for the model
    resp = client.models.count_tokens(
        model=model_name,
        contents=prompt
    )
    return resp.total_tokens
    

# Example
if __name__ == "__main__":
    count_tokens_gemini(prompt="Explain quantum computing in simple terms.")
