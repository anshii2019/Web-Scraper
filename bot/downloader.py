# downloader.py

from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from bot.config import *
from bot.utils import download_file

def login(page):
    print("🔐 Logging in...")
    page.goto(LOGIN_URL)
    page.fill(SELECTORS["username"], USERNAME)
    page.fill(SELECTORS["password"], PASSWORD)
    page.click(SELECTORS["submit"])
    page.wait_for_load_state("networkidle")
    print("✅ Logged in successfully.")

def crawl_website(page, visited=set()):
    parsed_start = urlparse(START_URL)
    base_domain = f"{parsed_start.scheme}://{parsed_start.netloc}"
    urls_to_visit = [START_URL]
    downloaded = set()

    while urls_to_visit:
        url = urls_to_visit.pop(0)
        if url in visited:
            continue
        visited.add(url)

        try:
            print(f"🌐 Visiting: {url}")
            page.goto(url, timeout=10000)
            html = page.content()
            soup = BeautifulSoup(html, "html.parser")

            for tag in soup.find_all(["a", "link", "iframe"]):
                href = tag.get("href") or tag.get("src")
                if href:
                    full_url = urljoin(url, href)
                    if any(full_url.lower().endswith(ext) for ext in ALLOWED_FILE_TYPES):
                        download_file(full_url, DOWNLOAD_DIR, downloaded)
                    elif base_domain in full_url and full_url not in visited:
                        urls_to_visit.append(full_url)

        except Exception as e:
            print(f"⚠️ Failed to visit {url}: {e}")
