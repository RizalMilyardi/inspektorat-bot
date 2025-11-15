import csv
from pathlib import Path

FILE = Path("data.csv")
FILE.parent.mkdir(exist_ok=True)  # pastikan folder ada (biasanya root project)

def append_row(row):
    header = ["user_id","kategori","nama","detail","timestamp"]
    file_exists = FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(header)
        writer.writerow(row)
