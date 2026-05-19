from auth.auth import get_access_token
from scraper.playlist_scraper import search_playlists
from scraper.details import extract_playlist_info
import pandas as pd
import time
import os


OUTPUT_PATH = "data/filtered_usa_playlists.csv"
QUERY_FILE = "queries.txt"
INDEX_FILE = "query_index.txt"


def read_lines(file_path):
    """Read non-empty stripped lines from a text file."""
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines() if line.strip()]


def read_int(file_path, default=0):
    """Read integer from file, fallback to default."""
    try:
        with open(file_path, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return default


def write_text(file_path, text):
    """Write text into file."""
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(str(text))


def save_to_csv(data, output_path):
    """Append scraped data to CSV."""
    if not data:
        return

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df = pd.DataFrame(data)
    df.to_csv(
        output_path,
        mode="a",
        index=False,
        header=not os.path.exists(output_path)
    )


def scrape_playlists(query, token, max_playlists=200, delay=1):
    """Scrape playlists for a given query."""
    seen_ids = set()
    collected = []

    for offset in range(0, max_playlists, 50):
        print(f"  Offset {offset}...")
        playlists = search_playlists(query, token, limit=50, offset=offset)

        if not playlists:
            print("  No more playlists.")
            break

        valid_count = 0
        for pl in playlists:
            playlist_id = pl.get("id")
            if not playlist_id or playlist_id in seen_ids:
                continue

            try:
                detail = extract_playlist_info(playlist_id, token)
            except Exception as e:
                print(f"  Error scraping {playlist_id}: {e}")
                continue

            time.sleep(delay)

            if detail:
                collected.append(detail)
                seen_ids.add(playlist_id)
                valid_count += 1

        print(f"   Added {valid_count} valid playlists from offset {offset}.")

        if valid_count == 0:
            break

    return collected


def main():
    token = get_access_token()
    if not token:
        print("Failed to get access token.")
        return

    queries = read_lines(QUERY_FILE)
    if not queries:
        return

    index = read_int(INDEX_FILE, default=0)
    query = queries[index % len(queries)]

    print(f"\n🔍 Scraping query: {query}")

    collected = scrape_playlists(query, token, max_playlists=200, delay=1)

    if collected:
        save_to_csv(collected, OUTPUT_PATH)
        print(f"Saved {len(collected)} playlists.")
    else:
        print("No valid playlists to save.")

    write_text(INDEX_FILE, index + 1)


if __name__ == "__main__":
    main()