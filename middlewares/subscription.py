from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery, TelegramObject
from config import CHANNEL_ID, CHANNEL_LINK
from keyboards.inline import subscription_keyboard

class SubscriptionMiddleware(BaseMiddleware):
    async def __call__(self, handler, event: TelegramObject, data: dict):
        user = data.get("event_from_user")
        if not user:
            return await handler(event, data)

        # Admin yoki kanal ID sozlanmagan bo'lsa tekshirishni o'tkazib yuborish
        if not CHANNEL_ID or str(CHANNEL_ID).strip() in ["", "0", "@instareka_uz_demo"]:
            return await handler(event, data)

        user_id = user.id

        # Allow user to click "check_subscription" button without getting blocked
        if isinstance(event, CallbackQuery) and event.data == "check_subscription":
            return await handler(event, data)

        bot = data["bot"]

        try:
            member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
            if member.status in ["creator", "administrator", "member"]:
                return await handler(event, data)
        except Exception as e:
            # Agar bot kanalda admin bo'lmasa yoki kanal topilmasa xatoni konsolga chiqaradi va bloklamaydi
            print(f"[Middleware Warning] Channel check error for {CHANNEL_ID}: {e}")
            return await handler(event, data)

        # Foydalanuvchi obuna bo'lmagan holat:
        text = (
            "⚠️ <b>Botdan foydalanish uchun rasmiy kanalimizga obuna bo'lishingiz lozim!</b>\n\n"
            "Kanalga a'zo bo'lgach, quyidagi <b>'✅ Obunani tekshirish'</b> tugmasini bosing."
        )

        if isinstance(event, Message):
            await event.answer(text, reply_markup=subscription_keyboard(CHANNEL_LINK), parse_mode="HTML")
        elif isinstance(event, CallbackQuery):
            await event.message.answer(text, reply_markup=subscription_keyboard(CHANNEL_LINK), parse_mode="HTML")
            await event.answer("⚠️ Avval kanalga a'zo bo'ling!", show_alert=True)
        
        return
