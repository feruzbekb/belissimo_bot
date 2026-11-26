from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters,
    CallbackQueryHandler,
)

from settings import TOKEN
from keyboards import VILOYATLAR,PRODUCTS
from callbacks import (
    start,
    ask_phone,
    ask_city,
    open_main_menu,
    send_menu,
    send_orders,
    send_branches,
    send_feedback,
    rate_service,
    send_settings,
    start_checkout,
    handle_checkout_inline,
    select_product
)


def main() -> None:
    updater = Updater(TOKEN)
    dispatcher = updater.dispatcher

   
    dispatcher.add_handler(
        handler=CommandHandler(command=["start", "boshlash"], callback=start)
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(["🇷🇺 Русский", "🇺🇿 O'zbekcha"]),
            callback=ask_phone,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🌐 Tilni o'zgartirish"),
            callback=start,
        )
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.contact | Filters.regex(r"^\+998"),
            callback=ask_city,
        )
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(VILOYATLAR),
            callback=open_main_menu,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🏙 Shaharni o'zgartirish"),
            callback=ask_city,
        )
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🍕 Menyu"),
            callback=send_menu,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("📖 Mening buyurtmalarim"),
            callback=send_orders,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🍕 Filiallarimiz"),
            callback=send_branches,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("✍️ Izoh"),
            callback=send_feedback,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("⚙️ Sozlamalar"),
            callback=send_settings,
        )
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(["⭐️⭐️⭐️⭐️⭐️", "⭐️⭐️⭐️⭐️", "⭐️⭐️⭐️", "⭐️⭐️", "⭐️"]),
            callback=rate_service,
        )
    )

    
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(["🏠 Bosh menyu", "⬅️ Orqaga"]),
            callback=open_main_menu,
        )
    )


    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(list(PRODUCTS.keys())),
            callback=select_product,
        )
    )

    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("📝 Rasmiylashtirish"),
            callback=start_checkout,
        )
    )

    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=handle_checkout_inline,
            pattern="^(pay:|delivery:)",
        )
    )

    updater.start_polling()
    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()