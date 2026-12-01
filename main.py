import os
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛒 Купить VPN", callback_data="buy")],
        [InlineKeyboardButton("👤 Мой профиль", callback_data="profile")],
        [InlineKeyboardButton("🌍 Серверы", callback_data="servers")],
        [InlineKeyboardButton("🆘 Поддержка", callback_data="support")]
    ]

    await update.message.reply_text(
        "🌪️ Добро пожаловать в VortexVPN!\n\n"
        "Быстрый и удобный VPN.\n\n"
        "Выберите действие:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "buy":
        text = "💎 Тарифы VortexVPN:\n\n1 месяц — 199 ₽\n3 месяца — 499 ₽"

    elif query.data == "profile":
        text = "👤 Ваш профиль VortexVPN"

    elif query.data == "servers":
        text = "🌍 Доступные серверы появятся скоро."

    else:
        text = "🆘 Поддержка VortexVPN"

    await query.message.reply_text(text)


def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    app.run_polling()


if __name__ == "__main__":
    main()
