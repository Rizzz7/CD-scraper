import os
import sys
import asyncio
import json


def _ensure_repo_root():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)


_ensure_repo_root()

from core.config import get_env
from core.logging import log_info
from downloader.downloader import download_all
from scraper.crawl import crawl_site_urls
from scraper.urls import URLS


def main():
    base_path = get_env("DOWNLOADS_DIR", default="downloads")
    user_agent = get_env("USER_AGENT", default="Mozilla/5.0")
    timeout = int(get_env("REQUEST_TIMEOUT", default="10"))
    retries = int(get_env("DEFAULT_RETRIES", default="3"))

    log_info("Starting crawl")
    all_links = asyncio.run(crawl_site_urls(URLS))

    download_all(all_links, base_path, {"User-Agent": user_agent}, timeout, retries)

    with open("data/all_links.json", "w") as f:
        json.dump(all_links, f, indent=4)


if __name__ == "__main__":
    main()
