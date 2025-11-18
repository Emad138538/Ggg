import os
import telebot
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
TARGET_CHAT = os.getenv("TARGET_CHAT")

SOURCE_CHATS = [x.strip().replace('@', '') for x in os.getenv("SOURCE_CHATS", "").split(",")]

CONFIG_PATTERN = re.compile(r"(vless://|vmess://|trojan://|ss://)[^\s]+")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode=None)

# Remove webhook to avoid conflict 409
bot.remove_webhook()

@bot.message_handler(func=lambda m: True)
def forward_message(message):
    text = message.text or ""
    matches = CONFIG_PATTERN.findall(text)

    if matches:
        bot.send_message(TARGET_CHAT, "\n".join(matches))
        print(f"Forwarded {len(matches)} configs")

print("Bot is running...")

# FIX: prevents 409 error
bot.infinity_polling(skip_pending=True, timeout=30)
