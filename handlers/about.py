from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

async def send_about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    about_text = (
        "ℹ️ *Tentang Bot Inspektorat Majalengka*\n\n"
        "Bot ini dibuat untuk membantu pelayanan konsultasi dan informasi seputar:\n"
        "• Pengelolaan Keuangan Daerah\n"
        "• Pengelolaan Keuangan Desa\n"
        "• Regulasi & Peraturan Terkait\n\n"
        "📍 Dikembangkan oleh Inspektorat Daerah Kabupaten Majalengka.\n"
        "Tujuan bot ini adalah mempermudah akses informasi, mempercepat respon konsultasi,\n"
        "dan meningkatkan transparansi layanan.\n\n"
        "Terima kasih sudah menggunakan layanan ini 🙏"
    )

    await update.message.reply_text(
        about_text,
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardMarkup(
            [["🏠 Kembali ke Menu Utama"]],
            resize_keyboard=True
        )
    )
