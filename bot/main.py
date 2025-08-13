from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
import os
import time

# --------------------
# USER INPUT
# --------------------
website_url = input("Website ka URL enter karo (login page ka): ").strip()
download_dir = "downloaded_files"

# Allowed file extensions
ALLOWED_FILE_TYPES = [".pdf", ".docx", ".xlsx", ".csv", ".zip", ".rar", ".xls", ".txt"]

# --------------------
# SELENIUM SETUP
# --------------------
if not os.path.exists(download_dir):
    os.makedirs(download_dir)

chrome_options = Options()
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": os.path.abspath(download_dir),
    "download.prompt_for_download": False,
    "directory_upgrade": True,
    "plugins.always_open_pdf_externally": True
})
chrome_options.add_argument("--start-maximized")

service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)

# --------------------
# OPEN WEBSITE & LOGIN
# --------------------
driver.get(website_url)
print("\n🔹 Please manually login... Script will auto-continue after login.")

initial_url = driver.current_url

# Wait until URL changes (login detected)
WebDriverWait(driver, 300).until(lambda d: d.current_url != initial_url)
print("✅ Login detected! Continuing script...")

# --------------------
# INFINITE SCROLL FUNCTION
# --------------------
def infinite_scroll(max_wait=5):
    """Scrolls until page end is reached."""
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(max_wait)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

# --------------------
# COLLECT & DOWNLOAD FILES
# --------------------
downloaded_links = set()

print("🔄 Scrolling & finding files...")
infinite_scroll()

links = driver.find_elements(By.TAG_NAME, "a")
for link in links:
    href = link.get_attribute("href")
    if href and any(href.lower().endswith(ext) for ext in ALLOWED_FILE_TYPES):
        if href not in downloaded_links:
            downloaded_links.add(href)

print(f"📂 {len(downloaded_links)} unique file(s) found for download.")

for file_url in downloaded_links:
    try:
        driver.get(file_url)
        time.sleep(2)
    except Exception as e:
        print(f"❌ Error downloading {file_url}: {e}")

print("🎯 All files downloaded in:", os.path.abspath(download_dir))
driver.quit()
