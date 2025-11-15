from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

# --- Import fungsi tampilkan menu utama ---
from handlers.menu_main import main_menu_keyboard

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler utama untuk command /start"""
    user = update.effective_user

    welcome_text = (
        f"Halo {user.first_name or 'Pengguna'}! 👋\n\n"
        "Selamat datang di *Bot Inspektorat Kabupaten Majalengka*.\n\n"
        "Silakan pilih menu yang tersedia di bawah ini 👇"
    )

    await update.message.reply_text(
        welcome_text,
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard()
    )
