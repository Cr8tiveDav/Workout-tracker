import requests
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

x_app_id = os.environ.get("X_APP_ID")
x_app_key = os.environ.get("X_APP_KEY")
base_url = "https://app.100daysofpython.dev"
calories_calculation_endpoint = f"{base_url}/v1/nutrition/natural/exercise"
sheety_endpoint = os.environ.get("SHEETY_ENDPOINT")
sheety_bearer_token = os.environ.get("SHEETY_BEARER_TOKEN")

headers = {
    "x-app-id": x_app_id,
    "x-app-key": x_app_key,
}

query = input("Tell me which exercise you did? ").strip()
if not query:
    print("No exercise entered. Exiting.")
    raise SystemExit(1)

body = {
    "query": query,
}

# Calculate calories burnt while working out using a natural language API
response = requests.post(url=calories_calculation_endpoint, json=body, headers=headers)
response.raise_for_status()
data = response.json()
exercises = data["exercises"]
print(exercises)

today = datetime.now()

for exercise in exercises:
    sheet_input = {
        "workout": {
            "date": today.strftime("%Y/%m/%d"),
            "time": today.strftime("%H:%M:%S"),
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],
        }
    }

    # Create a row in Google sheet using sheety
    sheety_headers = {"Authorization": f"Bearer {sheety_bearer_token}"}
    res = requests.post(url=sheety_endpoint, json=sheet_input, headers=sheety_headers)
    res.raise_for_status()