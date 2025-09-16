import os
from dotenv import load_dotenv

load_dotenv(override=True)

def initialize_configs():
    openai_api_key = os.getenv('OPENAI_API_KEY')

    