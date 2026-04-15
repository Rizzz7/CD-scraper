import os
import gdown

from core.logging import log_info, log_warn, log_ok, log_error
from core.metadata import detect_subject
from core.url_utils import extract_drive_file_id


def resolve_output_path(base_path, prof_name, subject, filename_or_folder):
    detected = detect_subject(filename_or_folder)
    if detected:
        return os.path.join(base_path, prof_name, detected)
    return os.path.join(base_path, prof_name, subject)


def should_skip_existing_folder(path):
    if not os.path.isdir(path):
        return False
    for _, _, files in os.walk(path):
        if files:
            return True
    return False


def download_drive_folder(url, base_path, prof_name, subject):
    log_info(f"Downloading folder: {url}")

    folder_name = url.split("/")[-1].split("?")[0]
    output_path = resolve_output_path(base_path, prof_name, subject, folder_name)
    os.makedirs(output_path, exist_ok=True)

    if should_skip_existing_folder(output_path):
        log_warn(f"Folder already exists, merging: {output_path}")

    gdown.download_folder(url, output=output_path, quiet=False)
    log_ok(f"Folder downloaded: {output_path}")


def download_drive_file(url, base_path, prof_name, subject):
    file_id = extract_drive_file_id(url)
    if not file_id:
        log_warn(f"Skipped drive link without file id: {url}")
        return

    output_dir = resolve_output_path(base_path, prof_name, subject, "drive_file")
    os.makedirs(output_dir, exist_ok=True)

    log_info(f"Downloading drive file: {url}")
    output_path = gdown.download(url, output=output_dir + os.sep, quiet=False)
    if not output_path:
        log_error(f"Drive file download failed: {url}")
        return

    log_ok(f"Drive file downloaded: {output_path}")

