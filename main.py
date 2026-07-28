import asyncio
import logging
from aiohttp import web
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN, PORT
from handlers.user import router as user_router
from handlers.admin import router as admin_router
from middlewares.subscription import SubscriptionMiddleware

# Logging sozlash
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(name)s - %(message)s")

async def handle_health_check(request):
    """Render.com Web Service ulanish va salomatlikni tekshirish fayli"""
    return web.Response(text="Instagram Reka Telegram Bot is running 24/7!", status=200)

async def start_web_server():
    """Render.com port bandligi va keep-alive uchun aiohttp server"""
    app = web.Application()
    app.router.add_get("/", handle_health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", PORT)
    await site.start()
    logging.info(f"Health check HTTP server started on port {PORT}")

async def main():
    if not BOT_TOKEN:
        logging.error("BOT_TOKEN ko'rsatilmadi!")
        return

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Middleware va Routerlarni ulash
    dp.message.outer_middleware(SubscriptionMiddleware())
    dp.callback_query.outer_middleware(SubscriptionMiddleware())
    
    dp.include_router(admin_router)
    dp.include_router(user_router)

    # Render porti uchun HTTP Serverni parallel ishga tushirish
    asyncio.create_task(start_web_server())

    logging.info("Bot ishga tushdi...")
    # Eskirgan habarlarni o'chirib tashlash
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot to'xtatildi!")
