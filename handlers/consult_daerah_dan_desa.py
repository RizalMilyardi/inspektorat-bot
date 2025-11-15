import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from storage.gsheets_store import append_row
from datetime import datetime
from config import ADMIN_CHAT_ID

logger = logging.getLogger(__name__)


async def consult_daerah_dan_desa_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message.text

    # --- Tombol kembali ke menu utama ---
    if message == "🏠 Kembali ke Menu Utama":
        context.user_data["mode"] = None
        context.user_data.pop("awaiting_question", None)
        from handlers.menu_main import main_menu_handler
        await main_menu_handler(update, context)
        return

    # --- Jika bukan dalam mode konsultasi → abaikan ---
    if context.user_data.get("mode") != "consult":
        return

    # --- Jika baru masuk mode konsultasi ---
    if "awaiting_question" not in context.user_data:
        context.user_data["awaiting_question"] = True

        reply_markup = ReplyKeyboardMarkup(
            [["🏠 Kembali ke Menu Utama"]],
            resize_keyboard=True
        )

        await update.message.reply_text(
            "✍️ Silakan tuliskan pertanyaan Anda terkait *keuangan daerah & desa*.\n"
            "Contoh: *Bagaimana langkah penyusunan APBDes?*",
            parse_mode="Markdown",
            reply_markup=reply_markup
        )
        return

    # --- Jika user mengirim pertanyaan → simpan ke Google Sheet ---
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = [
        timestamp,
        user.id,
        user.full_name,
        message,
        "",         # kolom jawaban admin
        "pending"   # status
    ]

    try:
        append_row(row)
        logger.info(f"Pertanyaan tersimpan dari user {user.id}: {message}")

        # --- Konfirmasi ke user ---
        await update.message.reply_text(
            "✅ Pertanyaan Anda sudah kami terima.\n"
            "Admin akan membalas secepatnya."
        )

        # --- Notifikasi ke Admin / Grup ---
        try:
            await context.bot.send_message(
                chat_id=ADMIN_CHAT_ID,
                text=(
                    "📥 *Konsultasi Baru Masuk*\n\n"
                    f"👤 *Nama:* {user.full_name}\n"
                    f"🆔 *User ID:* `{user.id}`\n"
                    f"💬 *Pertanyaan:* {message}\n\n"
                    "Silakan balas melalui Google Sheets atau gunakan perintah /reply."
                ),
                parse_mode="Markdown"
            )
        except Exception as e:
            logger.error(f"Gagal mengirim notifikasi admin: {e}")

    except Exception as e:
        logger.error(f"Gagal menyimpan ke Google Sheet: {e}")
        await update.message.reply_text("❌ Terjadi kesalahan saat menyimpan pertanyaan Anda. Coba lagi nanti.")
