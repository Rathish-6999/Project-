
import os
import requests
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

# 1. Send API key to server
try:
    response = requests.get(
        "https://httpbin.org/headers",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )
    response.raise_for_status()

    data = response.json()
    received_key = data.get("headers", {}).get("X-Api-Key")

    print("Server received key:", received_key)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Connection error.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


# 2. Handle timeout after 3 seconds
try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )
    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error. Please try again.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


# 3. Handle HTTP 500 error
try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )
    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Connection error.")


# 4. Parse nested JSON using .get()
nested_json = {
    "user": {
        "name": "Student",
        "details": {
            "email": "student@example.com",
            "address": {
                "city": "Coimbatore",
                "country": "India"
            }
        }
    }
}

result = {
    "name": nested_json.get("user", {}).get("name"),
    "email": nested_json.get("user", {}).get("details", {}).get("email"),
    "city": nested_json.get("user", {}).get("details", {}).get("address", {}).get("city")
}

# Save JSON to result.json
with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Nested JSON saved to result.json")
