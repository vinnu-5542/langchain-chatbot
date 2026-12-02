
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get OpenAI API key
api_key = os.getenv("OPENAI_API_KEY")

# Check whether API key is loaded
print("API key loaded:", bool(api_key))
