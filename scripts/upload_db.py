import os
import sys


def _ensure_repo_root():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)


_ensure_repo_root()

from core.config import get_env
from db.supabase_db import build_db_client, insert_file_record
from storage.supabase_storage import build_storage_client


def main():
    base_path = get_env("DOWNLOADS_DIR", default="downloads")
    table_name = get_env("SUPABASE_TABLE", default="files")

    storage = build_storage_client()
    db_client = build_db_client()

    for professor in os.listdir(base_path):
        professor_path = os.path.join(base_path, professor)
        if not os.path.isdir(professor_path):
            continue

        for subject in os.listdir(professor_path):
            subject_path = os.path.join(professor_path, subject)
            if not os.path.isdir(subject_path):
                continue

            for filename in os.listdir(subject_path):
                file_path = os.path.join(subject_path, filename)
                if not os.path.isfile(file_path):
                    continue

                storage_path = f"{professor}/{subject}/{filename}"
                public_url = storage.get_public_url(storage_path)
                insert_file_record(db_client, table_name, professor, subject, filename, public_url)


if __name__ == "__main__":
    main()
