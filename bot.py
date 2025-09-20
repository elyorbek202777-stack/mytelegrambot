import telebot
import os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Token Heroku Config Vars orqali qo'shiladi
TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()

    # Tugmalar uchun URL shablonlari (keyinchalik almashtirasiz)
    btn1 = InlineKeyboardButton("📢 Kanalga obuna bo‘lish", url="https://t.me/sening_kanaling")
    btn2 = InlineKeyboardButton("👤 Ega bilan bog‘lanish", url="https://t.me/sening_username")
    btn3 = InlineKeyboardButton("🎬 Kino", url="https://t.me/boshqa_kanal")

    markup.row(btn1)
    markup.row(btn2, btn3)

    bot.send_message(
        message.chat.id,
        "🇬🇧 Assalomu alaykum!\nQuyidagi tugmalardan foydalaning ⬇️",
        reply_markup=markup
    )

print("Bot ishlayapti...")
bot.infinity_polling()
