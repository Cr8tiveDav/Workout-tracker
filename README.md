# Workout Tracker (Natural Language Exercise + Google Sheets)

A Python CLI workout tracker that converts natural-language exercise descriptions (e.g., *"ran 3 miles and cycled 20 minutes"*) into structured duration and calorie data via a Nutrition/Exercise NLP API, then automatically logs each workout as a new row in Google Sheets using the [Sheety API](https://sheety.co/).

## Prerequisites

- Python 3.10+
- `requests` and `python-dotenv`
- An Exercise/Nutrition API App ID & API Key (`app.100daysofpython.dev` / Nutritionix-compatible endpoint)
- A Google Sheet connected to [Sheety](https://sheety.co/) with Bearer authentication enabled

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```
   ```env
   X_APP_ID=your_app_id
   X_APP_KEY=your_app_key
   SHEETY_ENDPOINT=https://api.sheety.co/<project-hash>/workoutTracking/workouts
   SHEETY_BEARER_TOKEN=your_sheety_bearer_token
   ```

---

## Step-by-Step Implementation Guide

### Step 1: Prepare Your Google Sheet

Create a Google Sheet (e.g., `Workout Tracking`) with a worksheet named **`workouts`** containing these exact column headers in Row 1:

| Date | Time | Exercise | Duration | Calories |
| :--- | :--- | :--- | :--- | :--- |

### Step 2: Connect the Sheet to Sheety

1. Sign in to [Sheety](https://sheety.co/) and create a new project linked to your Google Sheet.
2. Enable **`POST`** permission on the `workouts` sheet endpoint.
3. Under **Authentication**, enable **Bearer Token** and copy your token into `.env` as `SHEETY_BEARER_TOKEN`.
4. Copy your Sheety `POST` endpoint URL into `.env` as `SHEETY_ENDPOINT`.

### Step 3: Configure Nutrition / Exercise API Credentials

Add your `X_APP_ID` and `X_APP_KEY` to `.env`. The script sends these headers to `POST /v1/nutrition/natural/exercise` to parse plain-English exercise input into `name`, `duration_min`, and `nf_calories`.

### Step 4: Log a Workout

Run the script and enter what you did in plain English:

```bash
python main.py
```

Example prompt:

```text
Tell me which exercise you did? Ran 5k and did 30 minutes of cycling
```

For each parsed exercise, `main.py`:
1. Formats today's `date` (`YYYY/MM/DD`) and `time` (`HH:MM:SS`) via `datetime.now()`.
2. Formats `exercise` in Title Case along with `duration` and `calories`.
3. Sends a `POST` request with `Authorization: Bearer <SHEETY_BEARER_TOKEN>` to append a new row to your Google Sheet.

---

## Endpoints Used

| Step | Method | Endpoint | Auth |
| :--- | :--- | :--- | :--- |
| Parse exercise & calories | `POST` | `https://app.100daysofpython.dev/v1/nutrition/natural/exercise` | `x-app-id` & `x-app-key` headers |
| Append row to Google Sheet | `POST` | `https://api.sheety.co/<project-hash>/workoutTracking/workouts` | `Authorization: Bearer <token>` |
