import logging
from datetime import datetime, date
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from storage.gsheets_store import append_offline_row, get_offline_slots
from config import ADMIN_CHAT_ID

logger = logging.getLogger(__name__)

# --- Tombol menu utama default
MAIN_MENU = [["🏠 Kembali ke Menu Utama"]]

async def consult_offline_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    step = context.user_data.get("offline_step", 0)

    # --- Step 0: Mulai alur ---
    if step == 0:
        context.user_data["offline_step"] = 1
        await update.message.reply_text(
            "📅 Silakan ketik tanggal konsultasi (format: YYYY-MM-DD)."
        )
        return

    # --- Step 1: Input tanggal ---
    elif step == 1:
        try:
            input_date = datetime.strptime(text, "%Y-%m-%d").date()
        except ValueError:
            await update.message.reply_text("⚠️ Format tanggal salah. Gunakan format YYYY-MM-DD.")
            return

        if input_date <= date.today():
            await update.message.reply_text("⚠️ Tanggal harus H+1 atau lebih.")
            return

        context.user_data["tanggal"] = text
        context.user_data["offline_step"] = 2
        await update.message.reply_text(
            "🕐 Silakan ketik jam konsultasi (contoh: 09:00 - 09:30)."
        )
        return

    # --- Step 2: Input jam ---
    elif step == 2:
        used_slots = get_offline_slots(context.user_data["tanggal"])
        if text in used_slots:
            await update.message.reply_text("⚠️ Slot tersebut sudah terisi. Silakan pilih jam lain.")
            return

        context.user_data["jam"] = text
        context.user_data["offline_step"] = 3
        await update.message.reply_text("🏢 Masukkan nama instansi atau desa Anda:")
        return

    # --- Step 3: Input instansi ---
    elif step == 3:
        context.user_data["instansi"] = text
        context.user_data["offline_step"] = 4
        await update.message.reply_text("📞 Masukkan nomor WhatsApp/telepon Anda:")
        return

    # --- Step 4: Input kontak ---
    elif step == 4:
        context.user_data["kontak"] = text
        context.user_data["offline_step"] = 5
        await update.message.reply_text("🗒️ Sebutkan topik konsultasi singkat:")
        return

    # --- Step 5: Simpan data ---
    elif step == 5:
        context.user_data["topik"] = text
        user = update.effective_user

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        row = [
            timestamp,
            str(user.id),
            user.full_name,
            context.user_data["instansi"],
            context.user_data["tanggal"],
            context.user_data["jam"],
            context.user_data["kontak"],
            context.user_data["topik"],
            "pending"
        ]

        # Simpan ke spreadsheet ANTRIAN OFFLINE
        append_offline_row(row)

        # Kirim notifikasi ke admin
        await context.bot.send_message(
            chat_id=ADMIN_CHAT_ID,
            text=(
                "🆕 *Antrian Konsultasi Offline Baru*\n\n"
                f"👤 {user.full_name}\n"
                f"🏢 {context.user_data['instansi']}\n"
                f"📅 {context.user_data['tanggal']}\n"
                f"🕐 {context.user_data['jam']}\n"
                f"📞 {context.user_data['kontak']}\n"
                f"💬 {context.user_data['topik']}"
            ),
            parse_mode="Markdown"
        )

        # Konfirmasi ke user, tetap di layar tanpa reset menu dulu
        reply_markup = ReplyKeyboardMarkup(MAIN_MENU, resize_keyboard=True)
        await update.message.reply_text(
            "✅ Pendaftaran konsultasi offline Anda telah diterima!\n\n"
            f"📅 *Tanggal:* {context.user_data['tanggal']}\n"
            f"🕐 *Jam:* {context.user_data['jam']}\n"
            f"🏢 *Instansi:* {context.user_data['instansi']}\n\n"
            "Silakan tekan tombol di bawah untuk kembali ke Menu Utama.",
            parse_mode="Markdown",
            reply_markup=reply_markup
        )

        # Reset state baru setelah user menekan tombol
        context.user_data.clear()
        return

    # --- Step tidak cocok ---
    else:
        await update.message.reply_text("⚠️ Silakan ikuti instruksi dengan benar.")
        return
