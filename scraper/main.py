import asyncio
import json
import requests
import os
import gdown
import hashlib
from playwright.async_api import async_playwright
from urls import URLS


# ---------------- SCRAPER ----------------
async def scrape_page(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        print(f"Opening {url}")
        await page.goto(url)
        await page.wait_for_load_state("networkidle")

        links = await page.eval_on_selector_all(
            "a",
            "elements => elements.map(el => el.href)"
        )

        await browser.close()
        return links


# ---------------- CLEANING ----------------
def clean_filename(filename):
    name = filename.replace("_", " ").replace("-", " ")
    name = " ".join(name.split())
    return name


def detect_subject(filename):
    name = filename.lower()

    if "iee" in name or "electrical" in name:
        return "IEE"
    elif "network" in name:
        return "Networks"
    elif "math" in name:
        return "Mathematics"
    elif "control" in name:
        return "Control Systems"
    else:
        return None


# ---------------- HASHING ----------------
def get_file_hash(content):
    return hashlib.md5(content).hexdigest()


downloaded_hashes = set()


# ---------------- DOWNLOAD ----------------
def download_file(url, prof_name, subject):
    try:
        # GOOGLE DRIVE FOLDER
        if "drive.google.com/drive/folders" in url:
            print(f"Downloading folder: {url}")

            folder_name = url.split("/")[-1].split("?")[0]
            detected = detect_subject(folder_name)

            if detected:
                output_path = os.path.join("downloads", prof_name, detected)
            else:
                output_path = os.path.join("downloads", prof_name, subject)

            os.makedirs(output_path, exist_ok=True)

            gdown.download_folder(url, output=output_path, quiet=False)
            return

        # SKIP OTHER DRIVE LINKS
        if "drive.google.com" in url:
            print(f"Skipped non-folder drive link: {url}")
            return

        # FILE NAME CLEANING
        raw_name = url.split("/")[-1].split("?")[0]

        if "." not in raw_name:
            raw_name += ".pdf"

        filename = clean_filename(raw_name)

        # SUBJECT DETECTION
        detected = detect_subject(filename)

        if detected:
            output_path = os.path.join("downloads", prof_name, detected)
        else:
            output_path = os.path.join("downloads", prof_name, subject)

        os.makedirs(output_path, exist_ok=True)

        filepath = os.path.join(output_path, filename)

        # SKIP IF ALREADY EXISTS
        if os.path.exists(filepath):
            print(f"Skipped (exists): {filename}")
            return

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        r = requests.get(url, headers=headers, timeout=10)

        if r.status_code == 200:
            file_hash = get_file_hash(r.content)

            # SKIP DUPLICATE CONTENT
            if file_hash in downloaded_hashes:
                print(f"Skipped duplicate: {filename}")
                return

            downloaded_hashes.add(file_hash)

            with open(filepath, "wb") as f:
                f.write(r.content)

            print(f"Downloaded: {filename}")

        else:
            print(f"Failed: {url}")

    except Exception as e:
        print(f"Error: {url} | {e}")


# ---------------- MAIN ----------------
async def main():
    all_links = []

    for url in URLS:
        links = await scrape_page(url)
        await asyncio.sleep(2)

        useful_links = [
            link for link in links
            if any(x in link for x in [".pdf", ".doc", ".ppt", "drive.google.com"])
        ]

        parts = url.split("/")
        prof_name = parts[-2]

        url_part = parts[-1].lower()

        if "academic" in url_part:
            subject = "Academics"
        elif "publication" in url_part:
            subject = "Publications"
        elif "fdp" in url_part:
            subject = "FDPs"
        else:
            subject = "Other"

        for link in useful_links:
            all_links.append({
                "professor": prof_name,
                "subject": subject,
                "link": link
            })

    # REMOVE DUPLICATES (LINK LEVEL)
    seen = set()
    unique_links = []

    for item in all_links:
        if item["link"] not in seen:
            seen.add(item["link"])
            unique_links.append(item)

    all_links = unique_links

    # DOWNLOAD
    for item in all_links:
        link = item["link"]
        print(link)
        download_file(link, item["professor"], item["subject"])

    # SAVE JSON
    with open("data/all_links.json", "w") as f:
        json.dump(all_links, f, indent=4)


asyncio.run(main())