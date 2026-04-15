from fastapi import HTTPException
from supabase import create_client

from core.config import get_env


supabase_client = None


def build_supabase_client():
    url = get_env("SUPABASE_URL", required=True)
    key = get_env("SUPABASE_KEY", required=True)
    return create_client(url, key)


def get_supabase_client(client):
    if client is None:
        raise HTTPException(status_code=500, detail="Supabase client not configured")
    return client
