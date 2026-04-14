import json
from supabase import create_client

# 🔐 PASTE YOUR KEYS HERE
SUPABASE_URL = "https://blphewdkdqxtwzxubdtu.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJscGhld2RrZHF4dHd6eHViZHR1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzYxNTg4MzksImV4cCI6MjA5MTczNDgzOX0.EQ4OelSd36WIRKOF5wGPur4aUkHuF4Gg5eVLDz3MThc"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# LOAD DATA
with open("data/all_links.json", "r") as f:
    data = json.load(f)

# INSERT INTO DB
for item in data:
    supabase.table("files").insert({
        "professor": item["professor"],
        "subject": item["subject"],
        "link": item["link"]
    }).execute()

print("Upload complete")