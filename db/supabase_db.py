from supabase import create_client

from core.config import get_env
from core.logging import log_error, log_ok, log_skip


def build_db_client():
    supabase_url = get_env("SUPABASE_URL", required=True)
    supabase_key = get_env("SUPABASE_KEY", required=True)
    return create_client(supabase_url, supabase_key)


def db_record_exists(client, table_name, file_url):
    try:
        result = client.table(table_name).select("file_url").eq("file_url", file_url).execute()
        return bool(result.data)
    except Exception as e:
        log_error(f"Failed to check DB for {file_url}: {e}")
        return False


def insert_file_record(client, table_name, professor, subject, filename, file_url):
    if db_record_exists(client, table_name, file_url):
        log_skip(f"DB already has file_url: {file_url}")
        return

    try:
        client.table(table_name).insert({
            "professor": professor,
            "subject": subject,
            "filename": filename,
            "file_url": file_url,
        }).execute()
        log_ok(f"DB insert: {file_url}")
    except Exception as e:
        log_error(f"DB insert failed for {file_url}: {e}")

