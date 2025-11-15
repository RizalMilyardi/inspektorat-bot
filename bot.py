import os
import logging
from dotenv import load_dotenv
from telegram.ext import ApplicationBuilder, CommandHandler
from handlers.start import start_handler
from handlers.menu_main import main_menu_handler, fallback_handler
from handlers.admin_reply import reply_handler
from handlers.end import end_handler

# --- Logging untuk debug ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Load token ---
load_dotenv()
TOKEN = os.getenv("TG_BOT_TOKEN")


# --- Error handler global ---
async def error_handler(update, context):
    logger.error("Exception while handling an update:", exc_info=context.error)
    if update and hasattr(update, "message") and update.message:
        try:
            await update.message.reply_text("⚠️ Terjadi kesalahan. Coba lagi nanti.")
        except Exception:
            pass


# --- Fungsi utama menjalankan bot ---
def main():
    # Tambahkan timeout untuk read/write/pool
    app = (
        ApplicationBuilder()
        .token(TOKEN)
        .read_timeout(30)    # Timeout read request
        .write_timeout(30)   # Timeout write request
        .pool_timeout(30)    # Timeout connection pool
        .build()
    )

    # ✅ Command utama
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("reply", reply_handler))
    app.add_handler(CommandHandler("end", end_handler))

    # ✅ Handler umum untuk semua teks/menu
    app.add_handler(fallback_handler)

    # ✅ Global error handler
    app.add_error_handler(error_handler)

    logger.info("🤖 Bot sedang berjalan...")
    app.run_polling()


if __name__ == "__main__":
    main()
