import os

api_key = os.getenv("API_KEY")  # read from environment, never hard-code

if not api_key:
    print("API_KEY not set. Copy .env.example to .env and set it.")
else:
    print("API key loaded (value hidden).")
