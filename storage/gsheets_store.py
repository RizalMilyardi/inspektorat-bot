import gspread
import logging
import config

logger = logging.getLogger(__name__)

# Ambil konfigurasi dari config.py
CREDS_FILE = config.CREDS_FILE
SPREADSHEET_KONSULTASI = config.SPREADSHEET_KONSULTASI
SPREADSHEET_OFFLINE = config.SPREADSHEET_OFFLINE
SHEET_NAME_OFFLINE = config.SPREADSHEET_OFFLINE_SHEET_NAME

# Koneksi ke Google Sheets
gc = gspread.service_account(filename=CREDS_FILE)


# =====================================================================
# Helper: dapatkan worksheet atau buat otomatis jika tidak ada
# =====================================================================
def get_or_create_sheet(spreadsheet_name: str, sheet_name: str):
    try:
        ss = gc.open(spreadsheet_name)
    except Exception as e:
        logger.error(f"❌ Tidak bisa membuka spreadsheet '{spreadsheet_name}': {e}")
        raise

    try:
        return ss.worksheet(sheet_name)
    except gspread.exceptions.WorksheetNotFound:
        logger.warning(f"⚠️ Worksheet '{sheet_name}' tidak ada. Membuat baru...")

        try:
            sheet = ss.add_worksheet(title=sheet_name, rows=200, cols=20)

            # Buat header default untuk sheet offline
            if sheet_name == SHEET_NAME_OFFLINE:
                sheet.update("A1:I1", [[
                    "Timestamp",
                    "User ID",
                    "Nama",
                    "Instansi",
                    "Tanggal",
                    "Jam",
                    "Kontak",
                    "Topik",
                    "Status"
                ]])
                logger.info(f"✔ Header berhasil dibuat untuk sheet '{sheet_name}'.")

            return sheet

        except Exception as e:
            logger.error(f"❌ Gagal membuat worksheet '{sheet_name}': {e}")
            raise


# =====================================================================
# Sheet utama konsultasi (sheet pertama)
# =====================================================================
try:
    sheet_konsultasi = gc.open(SPREADSHEET_KONSULTASI).sheet1
except Exception as e:
    logger.error(f"❌ Tidak bisa membuka sheet konsultasi utama: {e}")
    sheet_konsultasi = None


# =====================================================================
# Fungsi append data
# =====================================================================
def append_row(row):
    """Tambah data ke sheet Konsultasi Keuangan Daerah & Desa"""
    try:
        if sheet_konsultasi:
            sheet_konsultasi.append_row(row)
        else:
            logger.error("❌ sheet_konsultasi tidak tersedia.")
    except Exception as e:
        logger.error(f"❌ Gagal append row konsultasi: {e}")


def append_offline_row(row):
    """Tambah data ke sheet Antrian Konsultasi Offline"""
    try:
        sheet = get_or_create_sheet(SPREADSHEET_OFFLINE, SHEET_NAME_OFFLINE)
        sheet.append_row(row)
    except Exception as e:
        logger.error(f"❌ Gagal append row offline: {e}")


def get_offline_slots(date_str: str):
    """Ambil semua slot jam terpakai untuk tanggal tertentu."""
    try:
        sheet = get_or_create_sheet(SPREADSHEET_OFFLINE, SHEET_NAME_OFFLINE)
        records = sheet.get_all_records()

        slots = [
            row.get("Jam")
            for row in records
            if row.get("Tanggal") == date_str
        ]

        return [s for s in slots if s]

    except Exception as e:
        logger.error(f"❌ Error get_offline_slots: {e}")
        return []
