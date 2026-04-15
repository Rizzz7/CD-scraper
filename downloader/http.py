import os
import hashlib
import requests

from core.logging import log_warn, log_error, log_ok
from core.metadata import clean_filename, ensure_extension, detect_subject


def resolve_output_path(base_path, prof_name, subject, filename):
    detected = detect_subject(filename)
    if detected:
        return os.path.join(base_path, prof_name, detected)
    return os.path.join(base_path, prof_name, subject)


def request_with_retries(session, url, headers, timeout, max_retries):
    for attempt in range(1, max_retries + 1):
        try:
            response = session.get(url, headers=headers, timeout=timeout)
            if response.status_code == 200:
                return response

            log_warn(f"Attempt {attempt}/{max_retries} failed: {url} (HTTP {response.status_code})")
        except Exception as e:
            log_warn(f"Attempt {attempt}/{max_retries} errored: {url} ({e})")

    return None


def get_file_hash(content):
    return hashlib.md5(content).hexdigest()


def download_http_file(url, base_path, prof_name, subject, session, headers, timeout, max_retries, downloaded_hashes):
    raw_name = url.split("/")[-1].split("?")[0]
    raw_name = ensure_extension(raw_name)
    filename = clean_filename(raw_name)

    output_path = resolve_output_path(base_path, prof_name, subject, filename)
    os.makedirs(output_path, exist_ok=True)

    filepath = os.path.join(output_path, filename)

    if os.path.exists(filepath):
        log_warn(f"Skipped existing file: {filepath}")
        return

    response = request_with_retries(session, url, headers, timeout, max_retries)
    if response is None:
        log_error(f"Failed after {max_retries} retries: {url}")
        return

    file_hash = get_file_hash(response.content)
    if file_hash in downloaded_hashes:
        log_warn(f"Skipped duplicate content: {filename}")
        return

    downloaded_hashes.add(file_hash)
    with open(filepath, "wb") as f:
        f.write(response.content)

    log_ok(f"Downloaded: {filepath}")

