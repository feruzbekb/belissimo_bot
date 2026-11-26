from telegram import Update, ParseMode
from telegram.ext import CallbackContext

from messages import (
    lang_msg,
    phone_msg,
    city_msg,
    interactive_msg,
    main_menu_msg,
    pizza_menu_msg,
    orders_msg,
    branches_msg,
    feedback_msg,
    settings_msg,
)
from keyboards import (
    PRODUCTS,
    lang_keyboard,
    phone_keyboard,
    cities_keyboard,
    interactive_keyboard,
    main_keyboard,
    menu_products_keyboard,
    product_action_keyboard,
    checkout_inline_keyboard,
    cart_keyboard,
    feedback_keyboard,
    settings_keyboard,
)



def start(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=lang_msg,
        reply_markup=lang_keyboard,
    )



def ask_phone(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=phone_msg,
        reply_markup=phone_keyboard,
    )



def ask_city(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=city_msg,
        reply_markup=cities_keyboard,
    )



def open_main_menu(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=interactive_msg,
        reply_markup=interactive_keyboard,
    )
    bot.send_message(
        chat_id=update.message.chat.id,
        text=main_menu_msg,
        reply_markup=main_keyboard,
    )



def send_menu(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    bot.send_message(
        chat_id=update.message.chat.id,
        text=pizza_menu_msg + "\n\nTanlash uchun pastdagi tugmalardan birini bosing 👇",
        parse_mode=ParseMode.HTML,
        reply_markup=menu_products_keyboard,
    )



def select_product(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    product_name = update.message.text
    price = PRODUCTS[product_name]

    context.user_data["selected_product"] = product_name

    text = (
        f"<b>{product_name}</b>\n\n"
        f"💰 Narxi: <b>{price:,} so'm</b>\n\n"
        "Buyurtma berish uchun «📝 Rasmiylashtirish» tugmasini bosing:"
    )
    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        parse_mode=ParseMode.HTML,
        reply_markup=product_action_keyboard,
    )



def start_checkout(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["pay_type"] = None
    context.user_data["delivery_type"] = None

    bot.send_message(
        chat_id=update.message.chat.id,
        text="To'lov turi va yetkazib berish usulini tanlang 👇",
        reply_markup=checkout_inline_keyboard,
    )



def handle_checkout_inline(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    query = update.callback_query
    data = query.data

    if data.startswith("pay:"):
        context.user_data["pay_type"] = data.split(":")[1]
    elif data.startswith("delivery:"):
        context.user_data["delivery_type"] = data.split(":")[1]

    query.answer("Tanlandi ✅")

    if context.user_data.get("pay_type") and context.user_data.get("delivery_type"):
        context.user_data["pay_type"] = None
        context.user_data["delivery_type"] = None

        bot.send_message(
            chat_id=query.message.chat.id,
            text="✅ Sizning buyurtmangiz 10-20 min da tayyor bo'ladi! 🍕",
            reply_markup=main_keyboard,
        )



def send_orders(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=orders_msg,
    )



def send_branches(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=branches_msg,
    )



def send_feedback(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=feedback_msg,
        reply_markup=feedback_keyboard,
    )



def rate_service(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    text = update.message.text

    if text == "⭐️⭐️⭐️⭐️⭐️":
        reply = "⭐️⭐️⭐️⭐️⭐️ (5/5) — Juda zo'r! Yuqori baho uchun katta rahmat! 😊"
    elif text == "⭐️⭐️⭐️⭐️":
        reply = "⭐️⭐️⭐️⭐️ (4/5) — Yaxshi! Xizmatimizni yanada yaxshilashga harakat qilamiz! 👍"
    elif text == "⭐️⭐️⭐️":
        reply = "⭐️⭐️⭐️ (3/5) — O'rtacha. Fikringiz uchun rahmat, kamchiliklarni tuzatamiz."
    elif text == "⭐️⭐️":
        reply = "⭐️⭐️ (2/5) — Yomon. Noqulaylik uchun uzr so'raymiz!"
    else:
        reply = "⭐️ (1/5) — Juda yomon. Xizmat sifatini albatta ko'rib chiqamiz!"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=reply,
        reply_markup=main_keyboard,
    )



def send_settings(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text=settings_msg,
        reply_markup=settings_keyboard,
    )