# ------------------------
# CONFIG
# ------------------------

# URLs
BASE_URL = input("🔗 Enter the URL of the website: ").strip()
LOGIN_URL = BASE_URL + "/"        # login page
START_URL = BASE_URL + "/dashboard"  # dashboard page

# Credentials (match Flask dummy login)
USERNAME = "testuser"
PASSWORD = "testpass"

# HTML element selectors for login page
SELECTORS = {
    "username": "#username",       # <input id="username">
    "password": "#password",       # <input id="password">
    "submit": "#loginButton"       # <button id="loginButton">
}

# Download settings
DOWNLOAD_DIR = "downloaded_files"

# File extensions allowed to download
ALLOWED_FILE_TYPES = [".pdf", ".docx", ".xlsx", ".csv", ".zip", ".rar", ".xls", ".txt"]
