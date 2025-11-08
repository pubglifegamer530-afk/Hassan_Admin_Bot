# main.py
import telebot
from config import BOT_TOKEN
from bot import forward_to_admin

user_bot = telebot.TeleBot(BOT_TOKEN)

@user_bot.message_handler(commands=['start'])
def start(message):
    user_bot.send_message(message.chat.id, "👋 Welcome! Type your message to contact admin.")

@user_bot.message_handler(func=lambda message: True)
def get_message(message):
    forward_to_admin(message)
    user_bot.send_message(message.chat.id, "✅ Your message has been sent to the admin.")

if __name__ == "__main__":
    print("🤖 User bot running...")
    user_bot.infinity_polling()