import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, MessageHandler, filters

from handlers.consult_daerah_dan_desa import consult_daerah_dan_desa_handler
from handlers.regulations import send_regulations_pdf
from handlers.consult_offline import consult_offline_handler
from handlers.faq import send_faq
from handlers.about import send_about

logger = logging.getLogger(__name__)

# ===========================
#   RESET STATE USER
# ===========================
def reset_state(context):
    """Membersihkan semua state agar tidak nyangkut antar menu."""
    context.user_data.clear()


# --- Menu utama ---
MAIN_MENU = [
    ["💡 Konsultasi Keuangan Daerah & Desa"],
    ["📘 Peraturan Keuangan Daerah & Desa"],
    ["🕓 Antri Konsultasi Offline"],
    ["❓ FAQ", "ℹ️ Tentang Bot"]
]

def main_menu_keyboard():
    """Helper biar modul lain bisa panggil menu utama"""
    return ReplyKeyboardMarkup(MAIN_MENU, resize_keyboard=True)


# --- Handler untuk /start ---
async def main_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reset_state(context)
    reply_markup = main_menu_keyboard()
    await update.message.reply_text(
        "👋 Selamat datang di *Bot Inspektorat Majalengka!*\n\n"
        "Silakan pilih salah satu menu di bawah ini 👇",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )
    logger.info(f"User {update.effective_user.id} menekan /start")


# --- Handler text menu utama ---
async def handle_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # ======================
    #   MODE KONSULTASI REGULER
    # ======================
    if context.user_data.get("mode") == "consult":
        await consult_daerah_dan_desa_handler(update, context)
        return

    # ======================
    #   MODE KONSULTASI OFFLINE
    # ======================
    if context.user_data.get("mode") == "offline":
        await consult_offline_handler(update, context)
        return

    # ======================
    #   MENU UTAMA
    # ======================

    if text == "💡 Konsultasi Keuangan Daerah & Desa":
        reset_state(context)
        context.user_data["mode"] = "consult"
        await consult_daerah_dan_desa_handler(update, context)
        return

    elif text == "📘 Peraturan Keuangan Daerah & Desa":
        reset_state(context)
        await send_regulations_pdf(update, context)
        return

    elif text == "🕓 Antri Konsultasi Offline":
        reset_state(context)
        context.user_data["mode"] = "offline"
        context.user_data["offline_step"] = 0
        await consult_offline_handler(update, context)
        return

    elif text == "❓ FAQ":
        reset_state(context)
        await send_faq(update, context)
        return

    elif text == "ℹ️ Tentang Bot":
        reset_state(context)
        await send_about(update, context)
        return

    elif text in ["Kembali", "🏠 Kembali ke Menu Utama", "Menu Utama"]:
        reset_state(context)
        await update.message.reply_text(
            "🏠 Anda telah kembali ke menu utama.",
            reply_markup=main_menu_keyboard()
        )
        return

    # ======================
    #   TEKS TIDAK DIKENAL
    # ======================
    else:
        await update.message.reply_text(
            "⚠️ Menu tidak dikenal. Silakan pilih dari tombol yang tersedia.",
            reply_markup=main_menu_keyboard()
        )
        logger.warning(f"Teks tidak dikenal: {text}")


# --- Fallback handler ---
fallback_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, handle_main_menu)
