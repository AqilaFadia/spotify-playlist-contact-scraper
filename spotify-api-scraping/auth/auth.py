import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_access_token():
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise ValueError("Missing SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET in .env file")

    url = "https://accounts.spotify.com/api/token"
    payload = {"grant_type": "client_credentials"}

    response = requests.post(url, data=payload, auth=(client_id, client_secret))

    if response.status_code != 200:
        raise Exception(f"Failed to get access token: {response.status_code} - {response.text}")

    return response.json().get("access_token")