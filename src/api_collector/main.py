import json
import logging
from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
OUTPUT_FILE = DATA_DIR / "posts.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        logger.info("Fetching posts from API...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        posts = response.json()

        if not isinstance(posts, list):
            raise ValueError("Expected a list of posts")

        logger.info("Successfully fetched %d posts.", len(posts))
        return posts

    except requests.Timeout:
        logger.error("The API request timed out.")
        raise

    except requests.ConnectionError:
        logger.error("Could not connect to API.")
        raise

    except requests.HTTPError:
        logger.exception("The API returned an HTTP error.")
        raise



def process_posts(posts, user_id=None):
    processed = []

    for post in posts:
        if user_id is not None and post["userId"] != user_id:
            continue

        processed.append({
            "id": post["id"],
            "userId": post["userId"],
            "title": post["title"],
        })

    logger.info("Processed %d posts.", len(processed))
    return processed

def save_posts(posts, file_path):
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(posts, file, indent=4, ensure_ascii=False)

        logger.info("Saved data to %s", file_path)

    except OSError:
        logger.exception("Failed to save posts.")
        raise




def main():
    try:
        posts = fetch_posts()
        filtered_posts = process_posts(posts, user_id=1)
        save_posts(filtered_posts, OUTPUT_FILE)

        logger.info("Data collection completed successfully.")

    except (requests.RequestException, ValueError, OSError):
        logger.error("Data collection failed.")
        return


if __name__ == "__main__":
    main()
