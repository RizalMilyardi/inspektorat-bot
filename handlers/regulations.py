import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

async def send_regulations_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mengirimkan file PDF peraturan keuangan"""
    file_path = os.path.join("files", "Peraturan_Keuangan.pdf")

    if not os.path.exists(file_path):
        await update.message.reply_text("⚠️ File PDF belum tersedia di folder `files/`.")
        return

    await update.message.reply_document(
        document=open(file_path, "rb"),
        caption="📘 *Peraturan Keuangan Daerah dan Desa*",
        parse_mode="Markdown"
    )

    # Setelah kirim file, beri tombol kembali ke menu utama
    await update.message.reply_text(
        "⬅️ Tekan tombol di bawah untuk kembali ke menu utama.",
        reply_markup=ReplyKeyboardMarkup(
            [["🏠 Kembali ke Menu Utama"]],
            resize_keyboard=True
        )
    )
