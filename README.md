# 🛡️ Inspektorat Bot – Cheat Sheet Migrasi

Bot Telegram untuk membantu proses pelaporan dan manajemen data di lingkungan Inspektorat.  
Dibangun menggunakan **Python 3.12**, **python-telegram-bot**, dan **Google Sheets (gspread)** untuk penyimpanan data.

---

## 🚀 Fitur Utama
- 📋 Menerima laporan dari pengguna langsung melalui chat Telegram.  
- 🧾 Menyimpan data otomatis ke Google Spreadsheet.  
- 🔍 Menampilkan laporan berdasarkan kategori atau tanggal.  
- ⚙️ Dapat dikembangkan untuk integrasi notifikasi, dashboard, dan sistem internal lainnya.

---

## 🧰 Teknologi yang Digunakan
- [Python 3.12](https://www.python.org/)  
- [python-telegram-bot 20.4](https://github.com/python-telegram-bot/python-telegram-bot)  
- [gspread 6.x](https://github.com/burnash/gspread)  
- [Google OAuth2](https://developers.google.com/identity/protocols/oauth2) untuk autentikasi 

## 1️⃣ Clone Repository
```bash
git clone https://github.com/username/inspektorat-bot.git
cd inspektorat-bot
2️⃣ Buat & Aktifkan Virtual Environment
bash
Copy code
python -m venv .venv
Windows: .venv\Scripts\activate

Linux/macOS: source .venv/bin/activate

3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Siapkan File .env
Buat file .env di root folder, isi:

bash
Copy code
BOT_TOKEN=isi_dengan_token_bot_telegram_anda
Jangan commit .env ke repo.

5️⃣ Jalankan Bot
bash
Copy code
python bot.py
✅ Bot siap digunakan di device baru!