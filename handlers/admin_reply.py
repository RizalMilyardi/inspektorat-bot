import logging
import gspread
from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_CHAT_ID, CREDS_FILE, SPREADSHEET_KONSULTASI

ADMIN_IDS = [ADMIN_CHAT_ID]

logger = logging.getLogger(__name__)

async def reply_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id not in ADMIN_IDS:
        await update.message.reply_text("⛔ Anda tidak memiliki izin menggunakan perintah ini.")
        return

    # Validasi format
    try:
        target_user_id = context.args[0]
        reply_text = " ".join(context.args[1:])
    except:
        await update.message.reply_text(
            "Format salah.\nGunakan:\n`/reply <user_id> balasan...`",
            parse_mode="Markdown"
        )
        return

    # Kirim ke user
    try:
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📢 *Jawaban Admin:*\n\n{reply_text}",
            parse_mode="Markdown"
        )
    except Exception as e:
        await update.message.reply_text(f"❌ Gagal mengirim ke user.\n{e}")
        return

    # Update Sheet
    gc = gspread.service_account(filename=CREDS_FILE)
    sheet = gc.open(SPREADSHEET_KONSULTASI).sheet1  # ganti bila pakai worksheet tertentu
    data = sheet.get_all_records()

    for i, row in enumerate(data, start=2):
        if str(row["User_ID"]) == str(target_user_id) and row["Status"] == "pending":
            sheet.update_cell(i, 5, reply_text)
            sheet.update_cell(i, 6, "sent")
            break

    await update.message.reply_text("✅ Jawaban berhasil dikirim & dicatat.")
    logger.info(f"Admin {user.id} membalas ke {target_user_id}: {reply_text}")
