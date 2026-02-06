import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv('GEMINI_API_KEY')

# Configure genai
genai.configure(api_key=API_KEY)

print("Fetching available models...\n")

try:
    # List all available models
    models = genai.list_models()
    
    print("Available models that support generateContent:")
    print("-" * 60)
    
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
            print(f"  Display Name: {model.display_name}")
            print()
    
except Exception as e:
    print(f"Error listing models: {e}")
