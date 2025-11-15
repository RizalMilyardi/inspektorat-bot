import os
from dotenv import load_dotenv

# Load environment variables dari .env
load_dotenv()

# ============================
# BOT CONFIG
# ============================
BOT_TOKEN = os.getenv("TG_BOT_TOKEN")  # token bot Telegram
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", "0"))  # ID admin utama

# ============================
# GOOGLE SHEETS
# ============================
CREDS_FILE = "credentials.json"  # file service account JSON

SPREADSHEET_KONSULTASI = os.getenv("SPREADSHEET_KONSULTASI", "Inspektorat Data")
SPREADSHEET_OFFLINE = os.getenv("SPREADSHEET_OFFLINE", "Antrian Konsultasi Offline")
SPREADSHEET_OFFLINE_SHEET_NAME = os.getenv("SPREADSHEET_OFFLINE_SHEET_NAME", "Antrian")
