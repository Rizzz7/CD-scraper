from supabase import create_client

from core.config import get_env


class StorageClient:
    def upload(self, storage_path, file_handle):
        raise NotImplementedError

    def get_public_url(self, storage_path):
        raise NotImplementedError

    def list(self, folder_path):
        raise NotImplementedError

    def exists(self, storage_path):
        folder_path, filename = split_storage_path(storage_path)
        items = self.list(folder_path)
        return any(item.get("name") == filename for item in items)


class SupabaseStorage(StorageClient):
    def __init__(self, client, bucket_name):
        self.client = client
        self.bucket_name = bucket_name

    def upload(self, storage_path, file_handle):
        return self.client.storage.from_(self.bucket_name).upload(
            path=storage_path,
            file=file_handle,
            file_options={"content-type": "application/octet-stream"}
        )

    def get_public_url(self, storage_path):
        return self.client.storage.from_(self.bucket_name).get_public_url(storage_path)

    def list(self, folder_path):
        return self.client.storage.from_(self.bucket_name).list(path=folder_path) or []


def split_storage_path(storage_path):
    parts = storage_path.strip("/").split("/")
    if len(parts) == 1:
        return "", parts[0]
    return "/".join(parts[:-1]), parts[-1]


def build_storage_client():
    supabase_url = get_env("SUPABASE_URL", required=True)
    supabase_key = get_env("SUPABASE_KEY", required=True)
    bucket_name = get_env("SUPABASE_BUCKET", default="bit-files")

    client = create_client(supabase_url, supabase_key)
    return SupabaseStorage(client, bucket_name)

