import json
import os
import math

JSON_PATH = os.path.join(os.path.dirname(__file__), "custom_hashtags.json")

DEFAULT_HASHTAGS = {
    "trend": {
        "title": "🚀 Reels & Rek Top Trendlar",
        "description": "Eng ko'p organik ko'rish beruvchi va tavsiya etiladigan umumiy trend hashtaglar:",
        "tags": [
            "#reels", "#reelsinstagram", "#viral", "#explorepage", "#trending",
            "#instareels", "#reelsuzb", "#uzbekistan", "#tashkent", "#reelsviral",
            "#reelsvideo", "#fyp", "#rek", "#rekomendatsii", "#top", "#viralvideo",
            "#instagood", "#explore", "#trendingreels", "#reelsindia", "#rekka"
        ]
    },
    "biznes": {
        "title": "💼 Biznes & Daromad",
        "description": "Biznes, investitsiya va shaxsiy o'sish kontentlari uchun:",
        "tags": [
            "#biznes", "#biznesuz", "#daromad", "#tadbirkorlik", "#motivatsiya",
            "#pul", "#moliya", "#investitsiya", "#successuz", "#startupuz",
            "#tashkentbiznes", "#biznesmakon", "#biznesgoya", "#moliyaerkinligi",
            "#biznesklub", "#daromadtopish", "#savdo", "#tadbirkor"
        ]
    },
    "mobilografiya": {
        "title": "📸 Mobilografiya",
        "description": "Video montaj, syomka va estetika kontentlari uchun:",
        "tags": [
            "#mobilografiya", "#videomaking", "#capcut", "#edituzb", "#contentcreator",
            "#reelsedit", "#cinematic", "#aesthetic", "#behindthescenes", "#iphonephotography",
            "#filmmaking", "#capcutedit", "#videocreator", "#mobilevideography",
            "#lightroomuz", "#montajuz", "#videoedit"
        ]
    },
    "motivatsiya": {
        "title": "🧠 Motivatsiya & Hikmatlar",
        "description": "Iqtiboslar, rivojlanish va psixologiya uchun:",
        "tags": [
            "#motivatsiya", "#ruhiyat", "#maqsad", "#omad", "#ilhom",
            "#hayot", "#aforizmlar", "#iqtibos", "#fikr", "#orzu",
            "#intilish", "#muvaffaqiyat", "#psixologiya", "#shaxsiyrivojlanish",
            "#hikmatlar", "#sabr", "#shukronalik"
        ]
    },
    "fashion": {
        "title": "👗 Beauty & Fashion",
        "description": "Styling, pardoz va kiyim-kechak kontenti uchun:",
        "tags": [
            "#fashionuz", "#styleuz", "#beautyuz", "#makeuptutorial", "#lookoftheday",
            "#outfitinspiration", "#kiyimlar", "#moda", "#styleinspo", "#makeuplover",
            "#tashtrend", "#beautytips", "#uzbekfashion", "#ootd",
            "#modauzb", "#makeuptime", "#dresses"
        ]
    },
    "food": {
        "title": "🍔 Food & Retseptlar",
        "description": "Taomlar, oshpazlik va restoranlar sharhi uchun:",
        "tags": [
            "#fooduz", "#milliytaomlar", "#retseptlar", "#foodblog", "#masalliqlar",
            "#pazandachilik", "#shirinliklar", "#tashkentfood", "#foodporn", "#recipe",
            "#delicious", "#homecooking", "#milliytam", "#fastfooduz",
            "#oshuz", "#somsa", "#yemaklar"
        ]
    },
    "auto": {
        "title": "🚗 Avto & Tech",
        "description": "Mashinalar, tuning va gadjetlar uchun:",
        "tags": [
            "#autouz", "#chevroletuz", "#avto", "#carstagram", "#carsuz",
            "#tuning", "#techuz", "#gadgets", "#malibu2", "#gentra",
            "#carsofinstagram", "#speed", "#tashkentcars", "#autoedit",
            "#byduz", "#cobaltuz", "#bmwuz"
        ]
    },
    "travel": {
        "title": "🌍 Sayohat & Manzaralar",
        "description": "Turizm, tabiat va sayohat videolari uchun:",
        "tags": [
            "#traveluz", "#nature", "#uzbekistantravel", "#samarkand", "#tashkent",
            "#travelblogger", "#bukhara", "#khiva", "#mountains", "#wanderlust",
            "#beautifuldestinations", "#travelphotography", "#naturelovers",
            "#chimgan", "#zaamin", "#travelgram"
        ]
    },
    "sport": {
        "title": "🏋️ Sport & Fitness",
        "description": "Workout, sport va sog'lom turmush tarzi uchun:",
        "tags": [
            "#fitnessuz", "#sportuz", "#gymuz", "#workout", "#bodybuilding",
            "#fitnesstips", "#soglomturmushtarzi", "#fitnes", "#sport", "#training",
            "#uzbeksport", "#gymmotivation", "#healthylifestyle",
            "#fituz", "#mashqlar", "#turnik"
        ]
    },
    "gaming": {
        "title": "🎮 Gaming & PUBG",
        "description": "O'yinlar, PUBG va kibersport videolar uchun:",
        "tags": [
            "#gaminguz", "#pubguz", "#pubgmobile", "#pubguzbekistan", "#cybersportuz",
            "#gamer", "#streameruz", "#gamingcommunity", "#pubghighlights", "#gameplay",
            "#pubgclips", "#montage", "#freefireuz", "#dota2uz", "#csgouz"
        ]
    },
    "education": {
        "title": "📚 Ta'lim & IELTS",
        "description": "Kitoblar, ta'lim, ingliz tili va talabalar uchun:",
        "tags": [
            "#talimuz", "#ieltsuz", "#ingliztili", "#uzbekistan_education", "#ilm",
            "#studentuz", "#kitoblar", "#englishuz", "#studygram", "#bilim",
            "#univer", "#learning", "#grammatika", "#reading"
        ]
    },
    "humor": {
        "title": "😂 Yumor & Vine",
        "description": "Prikol, vayn va kulgili kontentlar uchun:",
        "tags": [
            "#uzbvine", "#prikoluz", "#yumoruz", "#vinesuz", "#kulgulivideo",
            "#funnyuz", "#uzbeksmiles", "#prikollar", "#tiktokuz", "#vineuz",
            "#kulgu", "#hazil", "#prikollarchilarga"
        ]
    }
}

BANNED_HASHTAGS = {
    "#follow4follow", "#like4like", "#tagsforlikes", "#f4f", "#l4l",
    "#sub4sub", "#gainwithcarl", "#followme", "#instalike", "#spam"
}

def load_hashtags() -> dict:
    if os.path.exists(JSON_PATH):
        try:
            with open(JSON_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading custom_hashtags.json: {e}")
    save_hashtags(DEFAULT_HASHTAGS)
    return DEFAULT_HASHTAGS

def save_hashtags(data: dict):
    try:
        with open(JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving custom_hashtags.json: {e}")

HASHTAG_DATABASE = load_hashtags()

def add_new_hashtag(category_key: str, new_tag: str) -> bool:
    """Admin yangi hashtag qo'shishi uchun maxsus funksiya"""
    global HASHTAG_DATABASE
    if category_key not in HASHTAG_DATABASE:
        return False
    
    tags_to_add = [t.strip() for t in new_tag.replace("\n", " ").split() if t.strip()]
    added_count = 0

    for tag in tags_to_add:
        if not tag.startswith("#"):
            tag = f"#{tag}"
            
        if tag.lower() in BANNED_HASHTAGS:
            continue

        if tag not in HASHTAG_DATABASE[category_key]["tags"]:
            HASHTAG_DATABASE[category_key]["tags"].append(tag)
            added_count += 1
            
    if added_count > 0:
        save_hashtags(HASHTAG_DATABASE)
        return True
    return False

def get_clean_hashtags_page(category_key: str, page: int = 1, page_size: int = 8) -> tuple[str, int, int]:
    """Hashtaglarni sahifalab (pagination) chiqarish"""
    cat = HASHTAG_DATABASE.get(category_key)
    if not cat:
        return ("Hashtaglar topilmadi.", 1, 1)
    
    clean_tags = [tag for tag in cat["tags"] if tag.lower() not in BANNED_HASHTAGS]
    total_tags = len(clean_tags)
    total_pages = max(1, math.ceil(total_tags / page_size))
    
    # Page normalization
    page = max(1, min(page, total_pages))
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    page_tags = clean_tags[start_idx:end_idx]
    
    tags_formatted = " ".join(page_tags)
    
    res = f"<b>{cat['title']}</b>"
    if total_pages > 1:
        res += f" <i>({page}/{total_pages}-sahifa)</i>"
    res += "\n"
    res += f"<i>{cat['description']}</i>\n\n"
    res += f"<code>{tags_formatted}</code>\n\n"
    res += "💡 <i>Nusxalash uchun hashtaglar ustiga bir marta bosing!</i>"
    
    return (res, page, total_pages)

def search_hashtags_by_keyword(query: str) -> str:
    """Foydalanuvchi matn yoki #kalit so'z yuborganda mos hashtaglar qidiruvi"""
    query_clean = query.strip().lower().replace("#", "")
    matched_tags = []

    for cat_key, cat in HASHTAG_DATABASE.items():
        if query_clean in cat_key or query_clean in cat["title"].lower():
            matched_tags.extend(cat["tags"])
        else:
            for tag in cat["tags"]:
                if query_clean in tag.lower():
                    matched_tags.append(tag)

    unique_tags = list(dict.fromkeys(matched_tags))
    clean_tags = [tag for tag in unique_tags if tag.lower() not in BANNED_HASHTAGS]

    if not clean_tags:
        return (
            f"🔍 <b>'{query}'</b> bo'yicha maxsus hashtaglar topilmadi.\n\n"
            "Katalog bo'limidan tayyor kategoriyalarni tanlashingiz mumkin."
        )

    tags_formatted = " ".join(clean_tags[:20])
    res = f"🔍 <b>'{query}' Bo'yicha Top Hashtaglar:</b>\n\n"
    res += f"<code>{tags_formatted}</code>\n\n"
    res += "💡 <i>Nusxalash uchun hashtaglar ustiga bir marta bosing!</i>"
    return res
