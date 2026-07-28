from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data.hashtags import HASHTAG_DATABASE

def subscription_keyboard(channel_link: str) -> InlineKeyboardMarkup:
    """Majburiy kanal obunasi uchun tugmalar"""
    keyboard = [
        [InlineKeyboardButton(text="📢 Kanalga a'zo bo'lish", url=channel_link)],
        [InlineKeyboardButton(text="✅ Obunani tekshirish", callback_data="check_subscription")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def main_menu_keyboard(is_admin: bool = False) -> InlineKeyboardMarkup:
    """Bosh menyu tugmalari - faqat 2 ta asosiy tugma"""
    keyboard = [
        [InlineKeyboardButton(text="🚀 Rekga Chiqish Sirlari", callback_data="menu_tips")],
        [InlineKeyboardButton(text="🏷️ Trend Hashtaglar Katalogi", callback_data="menu_hashtags")]
    ]
    if is_admin:
        keyboard.append([InlineKeyboardButton(text="👑 Admin Panel (Hashtag Qo'shish)", callback_data="admin_panel")])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def hashtags_menu_keyboard() -> InlineKeyboardMarkup:
    """Hashtaglar kategoriyasi menyusi"""
    keyboard = []
    keys = list(HASHTAG_DATABASE.keys())
    
    for i in range(0, len(keys), 2):
        row = []
        k1 = keys[i]
        row.append(InlineKeyboardButton(text=HASHTAG_DATABASE[k1]["title"], callback_data=f"hash_{k1}_1"))
        if i + 1 < len(keys):
            k2 = keys[i+1]
            row.append(InlineKeyboardButton(text=HASHTAG_DATABASE[k2]["title"], callback_data=f"hash_{k2}_1"))
        keyboard.append(row)
        
    keyboard.append([InlineKeyboardButton(text="🔙 Bosh menyu", callback_data="main_menu")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def admin_category_keyboard() -> InlineKeyboardMarkup:
    """Admin yangi hashtag qo'shishi uchun kategoriya tanlash"""
    keyboard = []
    keys = list(HASHTAG_DATABASE.keys())
    for i in range(0, len(keys), 2):
        row = []
        k1 = keys[i]
        row.append(InlineKeyboardButton(text=HASHTAG_DATABASE[k1]["title"], callback_data=f"addtagcat_{k1}"))
        if i + 1 < len(keys):
            k2 = keys[i+1]
            row.append(InlineKeyboardButton(text=HASHTAG_DATABASE[k2]["title"], callback_data=f"addtagcat_{k2}"))
        keyboard.append(row)
        
    keyboard.append([InlineKeyboardButton(text="🔙 Bosh menyu", callback_data="main_menu")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def back_to_main_keyboard() -> InlineKeyboardMarkup:
    keyboard = [[InlineKeyboardButton(text="🔙 Bosh menyu", callback_data="main_menu")]]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def back_to_hashtags_keyboard(category_key: str = "", current_page: int = 1, total_pages: int = 1) -> InlineKeyboardMarkup:
    """Oldingi va Keyingi hashtaglar tugmalari bilan moslashuvchan menyu"""
    keyboard = []
    
    nav_row = []
    if current_page > 1:
        nav_row.append(InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"hash_{category_key}_{current_page - 1}"))
    if current_page < total_pages:
        nav_row.append(InlineKeyboardButton(text="➡️ Keyingi hashtaglar", callback_data=f"hash_{category_key}_{current_page + 1}"))
        
    if nav_row:
        keyboard.append(nav_row)
        
    keyboard.append([InlineKeyboardButton(text="📋 Boshqa kategoriyalar", callback_data="menu_hashtags")])
    keyboard.append([InlineKeyboardButton(text="🔙 Bosh menyu", callback_data="main_menu")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
