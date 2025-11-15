from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

async def send_faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    faq_text = (
        "❓ *Frequently Asked Questions (FAQ)*\n"
        "Berikut beberapa pertanyaan yang sering diajukan terkait keuangan daerah & desa:\n\n"
        "1. *Apa itu APBDes?*\n"
        "   APBDes adalah Anggaran Pendapatan dan Belanja Desa yang menjadi pedoman pengelolaan keuangan desa dalam satu tahun anggaran.\n\n"
        "2. *Siapa yang menyusun APBDes?*\n"
        "   APBDes disusun oleh Pemerintah Desa bersama Badan Permusyawaratan Desa (BPD).\n\n"
        "3. *Kapan batas waktu penyusunan APBDes?*\n"
        "   Paling lambat akhir bulan Januari tahun berjalan.\n\n"
        "4. *Apa fungsi Inspektorat dalam keuangan desa?*\n"
        "   Inspektorat melakukan pembinaan dan pengawasan atas pengelolaan keuangan desa & daerah.\n\n"
        "5. *Apakah konsultasi dilakukan gratis?*\n"
        "   Ya, seluruh layanan konsultasi Inspektorat Majalengka *gratis tanpa dipungut biaya*.\n\n"
        "6. *Bagaimana cara melakukan konsultasi online?*\n"
        "   Klik menu *📘 Peraturan Keuangan Daerah & Desa* dan tuliskan pertanyaan Anda.\n\n"
        "Untuk konsultasi lebih detail, silakan kirim pertanyaan langsung ya 😊"
    )

    await update.message.reply_text(
        faq_text,
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardMarkup(
            [["🏠 Kembali ke Menu Utama"]],
            resize_keyboard=True
        )
    )
