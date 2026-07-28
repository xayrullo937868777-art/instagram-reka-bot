VIRAL_TIPS = [
    {
        "title": "🎯 1. 3-Soniyalik Ilmoq (Hook)",
        "content": "Instagram algoritmi tomoshabinning videoda qancha qolishiga (Retention Rate) qaraydi. Videongizning dastlabki 3 soniyasida harakat, kutilmagan savol yoki yorqin matn ko'rsating. Masalan: 'Buni 90% odam bilmaydi...' yoki 'Siz ham shunday xatoga yo'l qo'yasizmi?'"
    },
    {
        "title": "🎵 2. Trend Audiodan unumli foydalanish",
        "content": "Instagram Explore bo'limida pastki chap burchagida o'sib borayotgan o'q (↗️) belgisi bo meyoriy audio bo'lsa, o'sha audioni saqlab qo'ying. Videongizga shu audioni qo'shing va u ustidan o'z ovozingizni qo'yib, trend audio ovozini 5-10% ga tushirib qo'ying."
    },
    {
        "title": "📝 3. CTA (Call-to-Action) - Izoh va Ulashish",
        "content": "Videolaringiz oxirida yoki caption (matn) qismida foydalanuvchini harakatga chorlang. Masalan: 'Ushbu videoni saqlab qo'ying', 'Izohda 'REK' deb yozing, to'liq faylni yuboraman' yoki 'Do'stingizga ulashing'. Ulashish (Share) va Saqlash (Save) ko'rishlar sonini keskin oshiradi!"
    },
    {
        "title": "⏱️ 4. Tezkor Kadrlar (Fast Cuts)",
        "content": "Kadrlar har 2-3 soniyada o'zgarishi kerak. Bir xil ko'rinishdagi uzoq video inson miyasini zeriktiradi. Har xil rakurslardan olingan lavhalarni montaj qiling va ekranga o'qilishi oson bo'lgan matnlar (Captions) joylang."
    },
    {
        "title": "📊 5. Yuqori Sifatda Yuklash (High Quality)",
        "content": "Instagram Sozlamalariga kiring -> 'Account' -> 'Data Usage' -> 'Upload at highest quality' opsiyasini yoqing. Videoni 1080x1920 (9:16) o'lchamda 30 yoki 60 fps da eksport qiling."
    },
    {
        "title": "🏷️ 6. Hashtag Strategiyasi",
        "content": "Hech qachon 30 ta ma'nosiz hashtag ishlatmang. 5-8 ta aniq mavzuga va trendga mos hashtag yetarli. Banned (taqiqlangan) hashtaglar ishlatsangiz videongiz Shadowban ga tushishi mumkin."
    }
]

VIRAL_HOOKS = [
    "🔥 'Ushbu sirdan keyin videolarim 100k+ ko'rildi...'",
    "🛑 'Agar Instagram yurgizayotgan bo'lsangiz, buni to'xtating!'",
    "🤫 'Buni hech qaysi bloger sizga aytmaydi...'",
    "💡 '3 ta eng katta xato, nimaga videolaringiz rekka chiqmaydi:'",
    "📈 'Instagram algoritmini aldashning oddiy usuli:'",
    "❓ 'Nege sizning videolariz 200 ta ko'rishda to'xtab qoladi?'"
]

def get_tips_text() -> str:
    res = "<b>🚀 INSTAGRAM REKGA CHIQISH SIRLARI VA FISHKALARI</b>\n\n"
    for tip in VIRAL_TIPS:
        res += f"<b>{tip['title']}</b>\n{tip['content']}\n\n"
    return res

def get_hooks_text() -> str:
    res = "<b>⚡️ VIDEONING DASTLABKI 3 SONIYASI UCHUN VIRAL ILMOQLAR (HOOKS)</b>\n\n"
    res += "Videongiz ustiga quyidagi sarlavhalardan birini yozib qo'ying:\n\n"
    for hook in VIRAL_HOOKS:
        res += f"👉 <code>{hook}</code>\n"
    res += "\n💡 <i>Matn ustiga bir marta bosing va nusxalab oling!</i>"
    return res
