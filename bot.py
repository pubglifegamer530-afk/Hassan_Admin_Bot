# bot.py
import telebot
from config import ADMIN_BOT_TOKEN, ADMIN_USER_ID

admin_bot = telebot.TeleBot(ADMIN_BOT_TOKEN)

@admin_bot.message_handler(commands=['start'])
def start(message):
    admin_bot.send_message(message.chat.id, "👋 Admin panel connected successfully!")

def forward_to_admin(user_message):
    """User bot se aaya message admin tak bhejta hai"""
    admin_bot.send_message(ADMIN_USER_ID,
        f"📩 New message from user:\n\n{user_message.text}\n\nUser ID: {user_message.chat.id}")

@admin_bot.message_handler(func=lambda message: message.reply_to_message is not None)
def reply_to_user(message):
    """Admin reply karta hai aur wo user tak chali jati hai"""
    try:
        text = message.reply_to_message.text
        user_id_line = [line for line in text.split("\n") if "User ID:" in line][0]
        user_id = int(user_id_line.split(":")[1].strip())

        from main import user_bot
        user_bot.send_message(user_id, f"📬 Admin: {message.text}")
    except Exception as e:
        admin_bot.send_message(ADMIN_USER_ID, f"⚠️ Error sending reply: {e}")