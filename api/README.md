# BIT-FILES API

Minimal FastAPI service that reads from Supabase.

## Environment

Set these variables before running:
- `SUPABASE_URL`
- `SUPABASE_KEY`
- `SUPABASE_TABLE` (optional, default: `files`)
- `SEARCH_COLUMN` (optional, default: `link`)

## Run

```powershell
python -m api.run_local
```

## Endpoints

- `GET /files`
- `GET /files?subject=IEE`
- `GET /search?q=keyword`
