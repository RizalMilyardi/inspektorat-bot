import gspread

def get_sheet(sheet_id: str, service_file: str):
    """Buka Google Sheet dengan kredensial JSON."""
    gc = gspread.service_account(filename=service_file)
    return gc.open_by_key(sheet_id).sheet1

def append_antrian(sheet, nama, instansi, username, timestamp):
    """Tambah satu baris antrian konsultasi offline."""
    sheet.append_row([nama, instansi, username or "-", timestamp])
