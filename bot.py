import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.environ["8780735502:AAHV9kM2MLHAQWMrQODF_lpmMowuxGu0Hnw"]
ADMIN_ID = 8667567480

PUBLIC_CHANNEL = "https://t.me/+2lsVGLoWqOgxNGM9"
SECOND_CHANNEL = "https://t.me/+HsYiE2bU7vs3MTU1"
VIP_LINK = "https://t.me/+UkGy-01gqrJhYTE9"
AFFILIATE_LINK = "https://broker-qx.pro/?lid=2304625"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting_id"] = False

    keyboard = [
        [InlineKeyboardButton("📢 আমার গ্রুপের লিংক", callback_data="groups")],
        [InlineKeyboardButton("💎 VIP JOIN", callback_data="vip")]
    ]

    await update.message.reply_text(
        "🔥 WELCOME TO TR9 VIP 🔥\n\n"
        "আপনার পছন্দের অপশন নির্বাচন করুন:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "groups":
        keyboard = [
            [InlineKeyboardButton("📢 PUBLIC CHANNEL", url=PUBLIC_CHANNEL)],
            [InlineKeyboardButton("📢 SECOND CHANNEL", url=SECOND_CHANNEL)]
        ]

        await query.message.reply_text(
            "আমাদের চ্যানেলে Join করুন:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "vip":
        context.user_data["waiting_id"] = True

        keyboard = [
            [InlineKeyboardButton("🚀 OPEN AFFILIATE LINK", url=AFFILIATE_LINK)]
        ]

        await query.message.reply_text(
            "💎 TR9 VIP MEMBERSHIP\n\n"
            "প্রথমে নিচের Affiliate Link-এ যান।\n\n"
            "এরপর আপনার Trader ID পাঠান।",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


async def receive_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_id"):
        return

    trader_id = update.message.text.strip()

    if len(trader_id) < 3 or len(trader_id) > 64:
        await update.message.reply_text("❌ সঠিক Trader ID পাঠান।")
        return

    user = update.effective_user

    try:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=(
                "🔥 NEW VIP REQUEST\n\n"
                f"Trader ID: {trader_id}\n"
                f"Name: {user.full_name}\n"
                f"Username: @{user.username or 'N/A'}\n"
                f"Telegram ID: {user.id}"
            )
        )

    except Exception:
        logging.exception("Admin notification failed")
        await update.message.reply_text(
            "দুঃখিত, এখন ID পাঠানো যাচ্ছে না। পরে চেষ্টা করুন।"
        )
        return

    context.user_data["waiting_id"] = False

    keyboard = [
        [InlineKeyboardButton("💎 JOIN VIP GROUP", url=VIP_LINK)]
    ]

    await update.message.reply_text(
        "✅ আপনার Trader ID গ্রহণ করা হয়েছে!\n\n"
        "নিচের বাটনে ক্লিক করে VIP Group-এ Join করুন।",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        CallbackQueryHandler(buttons, pattern="^(groups|vip)$")
    )
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_id)
    )

    print("TR9 VIP BOT STARTED")
    app.run_polling()


if __name__ == "__main__":
    main()
