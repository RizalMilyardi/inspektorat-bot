import gspread

SHEET_ID = "1Fl_fIKjNHgKv4df-0-aUXeu5W-5n3_TRsPgtzK--W98"
SERVICE_FILE = "credentials.json"

def get_sheet():
    gc = gspread.service_account(filename=SERVICE_FILE)
    return gc.open_by_key(SHEET_ID).sheet1
