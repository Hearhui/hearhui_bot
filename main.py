import os

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from util.logging import setup_logger

logger = setup_logger(name="hearhui_bot", log_file="logs/bot.log")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /start")
    await update.message.reply_text("Hello! I'm hearhui_bot.")


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN not set")
        return

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))

    logger.info("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
