import logging
from pathlib import Path
import argparse

import requests

from .services import fetch_posts, process_posts, save_posts, OUTPUT_FILE

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(
        description = ("Collect and filter posts from JSONPlaceholder.")
    )

    parser.add_argument(
        "--user-id",
        type=int,
        default=None,
        help="Only collect posts belonging to this user."
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_FILE,
        help=f"Output JSON file (default: {OUTPUT_FILE})"
    )

    return parser.parse_args()


def main():
    args = parse_args()

    try:
        posts = fetch_posts()
        filtered_posts = process_posts(posts,user_id=args.user_id)
        save_posts(filtered_posts, args.output)

        logger.info("Data collection completed successfully.")

    except (requests.RequestException, ValueError, OSError):
        logger.error("Data collection failed.")



if __name__ == "__main__":
    main()
