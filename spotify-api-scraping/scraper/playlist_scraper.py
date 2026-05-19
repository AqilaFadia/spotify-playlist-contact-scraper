import requests
import time


def search_playlists(query, token, limit=10, offset=0, market="US"):
    url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {
        "q": query,
        "type": "playlist",
        "limit": limit,
        "offset": offset,
        "market": market
    }

    while True:
        res = requests.get(url, headers=headers, params=params)

        if res.status_code == 429:
            retry_after = int(res.headers.get("Retry-After", 5))
            print(f"Rate limited on search. Waiting {retry_after} seconds...")
            time.sleep(retry_after)
            continue

        if res.status_code != 200:
            print(f"Failed to fetch playlists (status {res.status_code})")
            print(res.text)
            return []

        playlists = res.json().get("playlists", {}).get("items", [])
        results = []

        for p in playlists:
            if not p:
                continue

            playlist_id = p.get("id")
            if playlist_id:
                results.append({"id": playlist_id})

        return results