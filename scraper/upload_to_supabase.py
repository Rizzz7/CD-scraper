import os
from supabase import create_client

# ---------------- CONFIG ----------------
SUPABASE_URL = "https://blphewdkdqxtwzxubdtu.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJscGhld2RrZHF4dHd6eHViZHR1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzYxNTg4MzksImV4cCI6MjA5MTczNDgzOX0.EQ4OelSd36WIRKOF5wGPur4aUkHuF4Gg5eVLDz3MThc"

BUCKET_NAME = "bit-files"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


# ---------------- UPLOAD FUNCTION ----------------
def upload_file(file_path, storage_path):
    try:
        with open(file_path, "rb") as f:
            supabase.storage.from_(BUCKET_NAME).upload(
                path=storage_path,
                file=f,
                file_options={"content-type": "application/octet-stream"}
            )

        public_url = supabase.storage.from_(BUCKET_NAME).get_public_url(storage_path)

        print(f"✅ Uploaded: {storage_path}")
        return public_url

    except Exception as e:
        print(f"❌ Error: {file_path} → {e}")
        return None


# ---------------- MAIN ----------------
def main():
    base_path = "downloads"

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

                # path inside bucket
                storage_path = f"{prof}/{subject}/{file}"

                upload_file(file_path, storage_path)


if __name__ == "__main__":
    main()