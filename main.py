import logging
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = "8737498396:AAFsWjt-IZ4hJFM91i9ZEKWWGNJ8lQaS91Q"

# цены
PREMIUM_NORMAL = {
    "3": 13,
    "6": 18,
    "12": 31
}

PREMIUM_HIGH = {
    "3": 15,
    "6": 20,
    "12": 34
}

logging.basicConfig(level=logging.INFO)


# старт
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⭐ Купить Stars", callback_data="stars")],
        [InlineKeyboardButton("💎 Telegram Premium", callback_data="premium")],
        [InlineKeyboardButton("🔥 Дополнительная скидка", callback_data="sale")]
    ]

    await update.message.reply_text(
        "Добро пожаловать в магазин ⭐\n"
        "Здесь можно купить Stars и Telegram Premium",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# кнопки
async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "premium":
        prices = PREMIUM_HIGH
        if context.user_data.get("sale"):
            prices = PREMIUM_NORMAL

        keyboard = [
            [InlineKeyboardButton(f"3 месяца — {prices['3']}$", callback_data="buy3")],
            [InlineKeyboardButton(f"6 месяцев — {prices['6']}$", callback_data="buy6")],
            [InlineKeyboardButton(f"12 месяцев — {prices['12']}$", callback_data="buy12")],
            [InlineKeyboardButton("⬅ Назад", callback_data="back")]
        ]

        await query.edit_message_text(
            "💎 Telegram Premium",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "stars":
        keyboard = [
            [InlineKeyboardButton("100 ⭐", callback_data="stars100")],
            [InlineKeyboardButton("500 ⭐", callback_data="stars500")],
            [InlineKeyboardButton("1000 ⭐", callback_data="stars1000")],
            [InlineKeyboardButton("Свое число ⭐", callback_data="custom")],
            [InlineKeyboardButton("⬅ Назад", callback_data="back")]
        ]

        await query.edit_message_text(
            "⭐ Выберите количество Stars",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "sale":
        context.user_data["sale"] = True
        await query.edit_message_text(
            "🔥 Скидка активирована! Цены на Premium снизились.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Назад", callback_data="back")]])
        )

    elif data == "back":
        keyboard = [
            [InlineKeyboardButton("⭐ Купить Stars", callback_data="stars")],
            [InlineKeyboardButton("💎 Telegram Premium", callback_data="premium")],
            [InlineKeyboardButton("🔥 Дополнительная скидка", callback_data="sale")]
        ]

        await query.edit_message_text(
            "Добро пожаловать в магазин ⭐\n"
            "Здесь можно купить Stars и Telegram Premium",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


async def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(buttons))

    await application.run_polling()


if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
