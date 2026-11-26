from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


lang_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🇷🇺 Русский")],
        [KeyboardButton(text="🇺🇿 O'zbekcha")],
    ],
    resize_keyboard=True,
)


phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Mening raqamim", request_contact=True)],
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True,
)


VILOYATLAR = [
    "Toshkent",
    "Samarqand",
    "Buxoro",
    "Andijon",
    "Namangan",
    "Farg'ona",
    "Xorazm",
    "Navoiy",
    "Qashqadaryo",
    "Surxondaryo",
    "Jizzax",
    "Sirdaryo",
]

cities_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Toshkent"), KeyboardButton(text="Samarqand")],
        [KeyboardButton(text="Buxoro"), KeyboardButton(text="Andijon")],
        [KeyboardButton(text="Namangan"), KeyboardButton(text="Farg'ona")],
        [KeyboardButton(text="Xorazm"), KeyboardButton(text="Navoiy")],
        [KeyboardButton(text="Qashqadaryo"), KeyboardButton(text="Surxondaryo")],
        [KeyboardButton(text="Jizzax"), KeyboardButton(text="Sirdaryo")],
    ],
    resize_keyboard=True,
)


interactive_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🤩 Interaktiv menyu",
                web_app=WebAppInfo("https://bellissimo.uz"),
            )
        ]
    ]
)


main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍕 Menyu")],
        [
            KeyboardButton(text="📖 Mening buyurtmalarim"),
            KeyboardButton(text="🍕 Filiallarimiz"),
        ],
        [
            KeyboardButton(text="✍️ Izoh"),
            KeyboardButton(text="⚙️ Sozlamalar"),
        ],
    ],
    resize_keyboard=True,
)


feedback_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⭐️⭐️⭐️⭐️⭐️")],
        [KeyboardButton(text="⭐️⭐️⭐️⭐️")],
        [KeyboardButton(text="⭐️⭐️⭐️")],
        [KeyboardButton(text="⭐️⭐️")],
        [KeyboardButton(text="⭐️")],
        [KeyboardButton(text="🏠 Bosh menyu")],
    ],
    resize_keyboard=True,
)


settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🏙 Shaharni o'zgartirish"),
            KeyboardButton(text="🌐 Tilni o'zgartirish"),
        ],
        [
            KeyboardButton(text="🏠 Bosh menyu"),
            KeyboardButton(text="⬅️ Orqaga"),
        ],
    ],
    resize_keyboard=True,
)


product_action_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📝 Rasmiylashtirish")],
        [KeyboardButton(text="⬅️ Menyuga qaytish"), KeyboardButton(text="🏠 Bosh menyu")],
    ],
    resize_keyboard=True,
)

PRODUCTS = {
    "🍕 Pepperoni": 65000,
    "🍕 Margarita": 55000,
    "🍕 Tovuqli Donar": 72000,
    "🍕 4 Pishloq": 75000,
    "🥤 Coca-Cola (1.5 L)": 16000,
}

menu_products_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍕 Pepperoni"), KeyboardButton(text="🍕 Margarita")],
        [KeyboardButton(text="🍕 Tovuqli Donar"), KeyboardButton(text="🍕 4 Pishloq")],
        [KeyboardButton(text="🥤 Coca-Cola (1.5 L)")],
        [KeyboardButton(text="🏠 Bosh menyu")],
    ],
    resize_keyboard=True,
)
checkout_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="💳 Karta", callback_data="pay:karta"),
            InlineKeyboardButton(text="💵 Naqd", callback_data="pay:naqd"),
        ],
        [
            InlineKeyboardButton(text="🏃 Olib ketish", callback_data="delivery:olib_ketish"),
            InlineKeyboardButton(text="🚚 Kuryer", callback_data="delivery:kuryer"),
        ],
    ]
)
cart_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="✅ Buyurtmani tasdiqlash")],
        [KeyboardButton(text="🗑 Savatni tozalash"), KeyboardButton(text="🏠 Bosh menyu")],
    ],
    resize_keyboard=True,
)