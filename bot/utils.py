# utils.py
import os
import re
import requests

def sanitize_filename(filename):
    return re.sub(r'[\\/*?:"<>|]', "_", filename)

def download_file(url, base_folder, downloaded):
    try:
        filename = sanitize_filename(url.split("/")[-1])
        filepath = os.path.join(base_folder, filename)
        if url not in downloaded and not os.path.exists(filepath):
            print(f"📥 Downloading: {url}")
            r = requests.get(url)
            with open(filepath, "wb") as f:
                f.write(r.content)
            downloaded.add(url)
    except Exception as e:
        print(f"❌ Failed to download {url}: {e}")
