import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "8632705602:AAGjhrtjAQcBMSKFJhvIrqRlwpdBQnq4P90")

# Majburiy kanal username yoki ID si (Masalan: @kanal_username yoki -100123456789)
CHANNEL_ID = os.getenv("CHANNEL_ID", "")
CHANNEL_LINK = os.getenv("CHANNEL_LINK", "https://t.me/telegram")

ADMIN_ID = int(os.getenv("ADMIN_ID", "0")) if os.getenv("ADMIN_ID") else None
PORT = int(os.getenv("PORT", "8080"))
