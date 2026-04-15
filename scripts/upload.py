import os
import sys


def _ensure_repo_root():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)


_ensure_repo_root()

from core.config import get_env
from core.logging import log_error, log_skip
from storage.supabase_storage import build_storage_client
from db.supabase_db import build_db_client, insert_file_record


def is_duplicate_error(error):
    message = str(error)
    return "statusCode': 409" in message or "statusCode\": 409" in message or "Duplicate" in message


def upload_file(storage, db_client, table_name, file_path, storage_path, professor, subject, force_upload):
    filename = os.path.basename(file_path)

    if not force_upload and storage.exists(storage_path):
        public_url = storage.get_public_url(storage_path)
        log_skip(f"Already uploaded: {storage_path}")
        insert_file_record(db_client, table_name, professor, subject, filename, public_url)
        return

    for attempt in range(1, 4):
        try:
            with open(file_path, "rb") as f:
                storage.upload(storage_path, f)

            public_url = storage.get_public_url(storage_path)
            insert_file_record(db_client, table_name, professor, subject, filename, public_url)
            return
        except Exception as e:
            if force_upload and is_duplicate_error(e):
                public_url = storage.get_public_url(storage_path)
                log_skip(f"Already uploaded (duplicate): {storage_path}")
                insert_file_record(db_client, table_name, professor, subject, filename, public_url)
                return

            log_error(f"Attempt {attempt}/3 failed: {file_path} → {e}")

    log_error(f"Upload failed after 3 retries: {file_path}")


def main():
    base_path = get_env("DOWNLOADS_DIR", default="downloads")
    table_name = get_env("SUPABASE_TABLE", default="files")
    force_upload_academics = get_env("FORCE_UPLOAD_ACADEMICS", default="1") == "1"

    storage = build_storage_client()
    db_client = build_db_client()

    for prof in os.listdir(base_path):
        prof_path = os.path.join(base_path, prof)
        if not os.path.isdir(prof_path):
            continue

        for subject in os.listdir(prof_path):
            subject_path = os.path.join(prof_path, subject)
            if not os.path.isdir(subject_path):
                continue

            for file in os.listdir(subject_path):
                file_path = os.path.join(subject_path, file)
                if not os.path.isfile(file_path):
                    continue

                storage_path = f"{prof}/{subject}/{file}"
                force_upload = force_upload_academics and subject == "Academics"
                upload_file(storage, db_client, table_name, file_path, storage_path, prof, subject, force_upload)


if __name__ == "__main__":
    main()
