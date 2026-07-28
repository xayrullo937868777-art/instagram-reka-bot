from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery
from config import ADMIN_ID
from data.hashtags import add_new_hashtag, HASHTAG_DATABASE
from keyboards.inline import admin_category_keyboard, back_to_main_keyboard

router = Router()

class AddHashtagStates(StatesGroup):
    waiting_for_category = State()
    waiting_for_tag = State()

def is_user_admin(user_id: int) -> bool:
    # If ADMIN_ID is not configured (0), allow testing admin features or require matching ID
    if not ADMIN_ID or ADMIN_ID == 0:
        return True
    return user_id == ADMIN_ID

@router.message(Command("admin"))
async def cmd_admin(message: Message):
    if not is_user_admin(message.from_user.id):
        await message.answer("⚠️ Siz admin emassiz!")
        return

    admin_text = (
        "<b>👑 ADMIN PANEL</b>\n\n"
        "Botingizga yangi hashtaglar qo'shish va ularni boshqarish bo'limi.\n\n"
        "👇 Yangi hashtag qo'shish uchun mos kategoriyani tanlang:"
    )
    await message.answer(admin_text, reply_markup=admin_category_keyboard(), parse_mode="HTML")

@router.callback_query(F.data == "admin_panel")
async def cb_admin_panel(call: CallbackQuery):
    if not is_user_admin(call.from_user.id):
        await call.answer("⚠️ Siz admin emassiz!", show_alert=True)
        return

    admin_text = (
        "<b>👑 ADMIN PANEL</b>\n\n"
        "Botingizga yangi hashtaglar qo'shish va ularni boshqarish bo'limi.\n\n"
        "👇 Yangi hashtag qo'shish uchun mos kategoriyani tanlang:"
    )
    await call.message.edit_text(admin_text, reply_markup=admin_category_keyboard(), parse_mode="HTML")
    await call.answer()

@router.callback_query(F.data.startswith("addtagcat_"))
async def cb_select_category_for_add(call: CallbackQuery, state: FSMContext):
    if not is_user_admin(call.from_user.id):
        await call.answer("⚠️ Ruxsat yo'q!", show_alert=True)
        return

    cat_key = call.data.split("addtagcat_")[1]
    cat_info = HASHTAG_DATABASE.get(cat_key)
    
    await state.update_data(chosen_category=cat_key)
    await state.set_state(AddHashtagStates.waiting_for_tag)
    
    prompt_text = (
        f"➕ <b>'{cat_info['title']}' kategoriyasiga yangi hashtag qo'shish</b>\n\n"
        "Iltimos, qo'shmoqchi bo'lgan hashtagingizni yuboring.\n"
        "<i>Masalan: <code>#uzbrap</code> yoki <code>#reels2026</code></i>"
    )
    await call.message.edit_text(prompt_text, reply_markup=back_to_main_keyboard(), parse_mode="HTML")
    await call.answer()

@router.message(AddHashtagStates.waiting_for_tag)
async def process_new_tag_input(message: Message, state: FSMContext):
    data = await state.get_data()
    cat_key = data.get("chosen_category")
    new_tag = message.text.strip()
    
    if not cat_key or not new_tag:
        await message.answer("⚠️ Xatolik yuz berdi. Qaytadan urinib ko'ring.", reply_markup=back_to_main_keyboard())
        await state.clear()
        return

    success = add_new_hashtag(cat_key, new_tag)
    await state.clear()

    if success:
        await message.answer(
            f"✅ <b>Muvaffaqiyatli qo'shildi!</b>\n\n"
            f"<code>{new_tag}</code> hashtag <b>{HASHTAG_DATABASE[cat_key]['title']}</b> bo'limiga kiritildi.",
            reply_markup=back_to_main_keyboard(),
            parse_mode="HTML"
        )
    else:
        await message.answer(
            "⚠️ Ushbu hashtag allaqachon mavjud yoki taqiqlangan listda bo'lishi mumkin.",
            reply_markup=back_to_main_keyboard()
        )
