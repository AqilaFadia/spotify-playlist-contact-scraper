import requests
import time
from utils.extract_contact import extract_contact_info


def get_playlist_detail(playlist_id, token):
    url = f"https://api.spotify.com/v1/playlists/{playlist_id}"
    headers = {"Authorization": f"Bearer {token}"}

    while True:
        res = requests.get(url, headers=headers)

        if res.status_code == 429:
            retry_after = int(res.headers.get("Retry-After", 5))
            print(f"Rate limited. Waiting {retry_after} seconds...")
            time.sleep(retry_after)
            continue

        if res.status_code != 200:
            print(f"Failed to fetch playlist detail: {playlist_id}")
            print(f"Status Code: {res.status_code}")
            print(f"Response: {res.text}")  
            return None

        return res.json()


def is_playlist_relevant_to_market(tracks_items, target_market="US", threshold=0.6):
    checked = 0
    available = 0

    for item in tracks_items:
        track = item.get("track")
        if not track:
            continue

        markets = track.get("available_markets")

        if not markets:
            continue

        checked += 1
        if target_market in markets:
            available += 1

    if checked == 0:
        return True

    return (available / checked) >= threshold


def extract_playlist_info(playlist_id, token, target_market="US", min_saves=1000):
    detail = get_playlist_detail(playlist_id, token)
    if not detail:
        return None

    followers = detail.get("followers", {}).get("total", 0)
    description = detail.get("description") or ""
    playlist_name = detail.get("name")
    playlist_url = detail.get("external_urls", {}).get("spotify")

    tracks = detail.get("tracks", {}).get("items", [])

    contact = extract_contact_info(description)

    # filtering
    if followers < min_saves:
        return None

    if not contact:
        return None

    if not is_playlist_relevant_to_market(tracks, target_market, threshold=0.4):
        return None

    return {
        "playlist_id": playlist_id,
        "playlist_name": playlist_name,
        "playlist_url": playlist_url,
        "description": description,
        "followers": followers,
        "contact": contact
    }