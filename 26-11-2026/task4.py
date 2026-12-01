import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

data = {}
try:
    r = requests.get("https://httpbin.org/headers",
                     headers={"X-API-Key": API_KEY}, timeout=5)
    data = r.json()
    # httpbin title-cases header names -> X-Api-Key
    key = data.get("headers", {}).get("X-Api-Key")
    print(f"Server received key: {key}")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")


try:
    requests.get("https://httpbin.org/delay/10", timeout=3)
except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error")


try:
    r = requests.get("https://httpbin.org/status/500", timeout=5)
    r.raise_for_status()
except requests.exceptions.HTTPError:
    print("Server error 500 handled")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")

# 4. Save parsed nested JSON to result.json
result = {
    "key_received": data.get("headers", {}).get("X-Api-Key"),
    "host": data.get("headers", {}).get("Host"),
}
with open("result.json", "w") as f:
    json.dump(result, f, indent=4)


# Bonus: retry up to 3 times on timeout
def safe_get(url, timeout=5, retries=3):
    for attempt in range(1, retries + 1):
        try:
            return requests.get(url, timeout=timeout)
        except requests.exceptions.Timeout:
            print(f"Attempt {attempt} timed out")
        except requests.exceptions.ConnectionError:
            print("Connection error")
            return None
    print("Giving up after 3 timeouts")
    return None


safe_get("https://httpbin.org/delay/10", timeout=2)
