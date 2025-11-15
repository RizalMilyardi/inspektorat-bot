from telegram import Update
from telegram.ext import ContextTypes
from handlers.menu_main import main_menu_keyboard

async def end_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mengakhiri percakapan dan kembali ke menu utama"""
    await update.message.reply_text(
        "Percakapan telah diakhiri. Anda kembali ke menu utama 🏠",
        reply_markup=main_menu_keyboard()
    )
    return -1  # untuk keluar dari semua state di ConversationHandler
