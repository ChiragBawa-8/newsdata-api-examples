
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("NEWSDATA_API_KEY")

if not API_KEY:
    raise ValueError(
        "\nAPI key not found!\n"
        "1. Copy .env.example to .env in the project root\n"
        "2. Add your key: NEWSDATA_API_KEY=pub_...\n"
        "3. Save and rerun the script\n"
    )

print("API key loaded successfully from .env")