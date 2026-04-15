import requests

from core.logging import log_error
from downloader.drive import download_drive_folder, download_drive_file
from downloader.http import download_http_file


def is_drive_folder(url):
    return "drive.google.com/drive/folders" in url


def is_drive_link(url):
    return "drive.google.com" in url


def download_file(item, base_path, session, headers, timeout, max_retries, downloaded_hashes):
    url = item["link"]
    prof_name = item["professor"]
    subject = item["subject"]

    try:
        if is_drive_folder(url):
            download_drive_folder(url, base_path, prof_name, subject)
            return

        if is_drive_link(url):
            download_drive_file(url, base_path, prof_name, subject)
            return

        download_http_file(url, base_path, prof_name, subject, session, headers, timeout, max_retries, downloaded_hashes)
    except Exception as e:
        log_error(f"Error downloading {url} | {e}")


def download_all(items, base_path, headers, timeout, max_retries):
    downloaded_hashes = set()
    with requests.Session() as session:
        for item in items:
            download_file(item, base_path, session, headers, timeout, max_retries, downloaded_hashes)

