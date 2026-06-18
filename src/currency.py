import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("EXCHANGE_API_KEY")
BASE_URL = "https://v6.exchangerate-api.com/v6"


def get_usd_rate():
    if not API_KEY:
        raise RuntimeError(
            "EXCHANGE_API_KEY not found in .env file."
        )
    url = f"{BASE_URL}/{API_KEY}/latest/SGD"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if data.get("result") != "success":
        raise RuntimeError(f"API error: {data.get('error-type', 'unknown')}")
    return float(data["conversion_rates"]["USD"])
