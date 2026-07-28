from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from config import CHANNEL_ID, CHANNEL_LINK, ADMIN_ID
from keyboards.inline import (
    main_menu_keyboard,
    hashtags_menu_keyboard,
    back_to_main_keyboard,
    back_to_hashtags_keyboard
)
from data.hashtags import get_clean_hashtags_page, search_hashtags_by_keyword
from data.tips import get_tips_text

router = Router()

def check_admin(user_id: int) -> bool:
    if not ADMIN_ID or ADMIN_ID == 0:
        return True
    return user_id == ADMIN_ID

@router.message(CommandStart())
async def cmd_start(message: Message):
    is_admin = check_admin(message.from_user.id)
    welcome_text = (
        f"Assalomu alaykum, <b>{message.from_user.full_name}</b>! 👋\n\n"
        "<b>Instagram Rekga Chiqish & Trend Hashtaglar Botiga xush kelibsiz!</b>\n\n"
        "Ushbu bot orqali siz:\n"
        "🔹 Reels videolarni rek (rekomendatsiya)ga chiqarish sirlarini bilib olasiz.\n"
        "🔹 Faqat toza, taqiqlanmagan (no-shadowban) va trend hashtaglar olasiz.\n"
        "🔹 Istalgan so'z yoki hashtag yuborib (masalan: <code>#sport</code> yoki <code>biznes</code>) mos taglarni qidirasiz.\n\n"
        "👇 Kerakli bo'limni tanlang:"
    )
    await message.answer(welcome_text, reply_markup=main_menu_keyboard(is_admin), parse_mode="HTML")

@router.callback_query(F.data == "check_subscription")
async def cb_check_subscription(call: CallbackQuery):
    is_admin = check_admin(call.from_user.id)
    if not CHANNEL_ID or str(CHANNEL_ID).strip() in ["", "0", "@instareka_uz_demo"]:
        await call.answer("✅ Kanal obunasi tasdiqlandi!", show_alert=True)
        await call.message.edit_text(
            "<b>Bosh menyu:</b>",
            reply_markup=main_menu_keyboard(is_admin),
            parse_mode="HTML"
        )
        return

    try:
        member = await call.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=call.from_user.id)
        if member.status in ["creator", "administrator", "member"]:
            await call.answer("✅ Rahmat! Obuna tasdiqlandi.", show_alert=True)
            await call.message.edit_text(
                "🎉 <b>Obunangiz muvaffaqiyatli tasdiqlandi!</b>\n\nQuyidagi tugmalar orqali bot imkoniyatlaridan foydalanishingiz mumkin:",
                reply_markup=main_menu_keyboard(is_admin),
                parse_mode="HTML"
            )
        else:
            await call.answer("❌ Siz hali kanalga obuna bo'lmadingiz!", show_alert=True)
    except Exception as e:
        await call.answer("✅ Obuna tasdiqlandi!", show_alert=True)
        await call.message.edit_text(
            "<b>Bosh menyu:</b>",
            reply_markup=main_menu_keyboard(is_admin),
            parse_mode="HTML"
        )

@router.callback_query(F.data == "main_menu")
async def cb_main_menu(call: CallbackQuery):
    is_admin = check_admin(call.from_user.id)
    await call.message.edit_text(
        "👇 <b>Bosh menyu. Kerakli bo'limni tanlang:</b>",
        reply_markup=main_menu_keyboard(is_admin),
        parse_mode="HTML"
    )
    await call.answer()

@router.callback_query(F.data == "menu_tips")
async def cb_menu_tips(call: CallbackQuery):
    text = get_tips_text()
    await call.message.edit_text(text, reply_markup=back_to_main_keyboard(), parse_mode="HTML")
    await call.answer()

@router.callback_query(F.data == "menu_hashtags")
async def cb_menu_hashtags(call: CallbackQuery):
    text = (
        "<b>🏷️ TREND HASHTAGLAR KATALOGI</b>\n\n"
        "O'zingizga kerakli yo'nalishni (kategoriyani) tanlang.\n"
        "<i>Barcha hashtaglar tekshirilgan va organik qamrovni oshirish uchun moslangan.</i>"
    )
    await call.message.edit_text(text, reply_markup=hashtags_menu_keyboard(), parse_mode="HTML")
    await call.answer()

@router.callback_query(F.data.startswith("hash_"))
async def cb_category_hashtags(call: CallbackQuery):
    parts = call.data.split("_")
    cat_key = parts[1]
    page = int(parts[2]) if len(parts) > 2 else 1
    
    text, current_page, total_pages = get_clean_hashtags_page(cat_key, page)
    await call.message.edit_text(
        text,
        reply_markup=back_to_hashtags_keyboard(cat_key, current_page, total_pages),
        parse_mode="HTML"
    )
    await call.answer()

@router.message(F.text & ~F.text.startswith("/"))
async def handle_user_text_search(message: Message):
    """Foydalanuvchi matn yuborganda (masalan '#biznes' yoki 'sport') avtomatik hashtag topib beradi"""
    query = message.text.strip()
    result_text = search_hashtags_by_keyword(query)
    await message.answer(result_text, reply_markup=back_to_main_keyboard(), parse_mode="HTML")
