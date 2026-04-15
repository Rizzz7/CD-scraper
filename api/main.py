import os
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException, Query
from supabase import create_client

from api.db import build_supabase_client, get_supabase_client
from api.models import FileListResponse, FileRecord, SearchResponse


TABLE_NAME = os.getenv("SUPABASE_TABLE", "files")
SEARCH_COLUMN = os.getenv("SEARCH_COLUMN", "link")

app = FastAPI(title="BIT-FILES API")

supabase_client = None


def fetch_files(limit: int, offset: int, subject: Optional[str] = None) -> List[Dict[str, Any]]:
    client = get_supabase_client(supabase_client)
    query = client.table(TABLE_NAME).select("*").range(offset, offset + limit - 1)
    if subject:
        query = query.eq("subject", subject)
    result = query.execute()
    return result.data or []


def search_files(keyword: str) -> List[Dict[str, Any]]:
    client = get_supabase_client(supabase_client)
    result = client.table(TABLE_NAME).select("*").ilike(SEARCH_COLUMN, f"%{keyword}%").execute()
    return result.data or []


@app.on_event("startup")
def on_startup():
    global supabase_client
    supabase_client = build_supabase_client()


@app.get("/files", response_model=FileListResponse)
def get_files(
    subject: Optional[str] = None,
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
):
    try:
        rows = fetch_files(limit=limit, offset=offset, subject=subject)
        data = [FileRecord.from_row(row) for row in rows]
        return {"data": data, "limit": limit, "offset": offset}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.get("/search", response_model=SearchResponse)
def search(q: str = Query(..., min_length=1)):
    try:
        rows = search_files(keyword=q)
        data = [FileRecord.from_row(row) for row in rows]
        return {"data": data}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
