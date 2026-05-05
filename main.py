import asyncio
import os
import random
from datetime import datetime

import httpx
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from util.logging import setup_logger

QUOTES = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Be the change you wish to see in the world. – Mahatma Gandhi",
    "Stay hungry, stay foolish. – Steve Jobs",
    "In the middle of difficulty lies opportunity. – Albert Einstein",
    "It does not matter how slowly you go as long as you do not stop. – Confucius",
    "The best time to plant a tree was 20 years ago. The second best time is now. – Chinese Proverb",
    "Simplicity is the ultimate sophistication. – Leonardo da Vinci",
    "Do or do not. There is no try. – Yoda",
]

logger = setup_logger(name="hearhui_bot", log_file="logs/bot.log")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /start")
    await update.message.reply_text("Hello! I'm hearhui_bot.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /help")
    await update.message.reply_text(
        "Available commands:\n"
        "/start - Start the bot\n"
        "/help - Show this help message\n"
        "/echo <message> - Repeat your message\n"
        "/time - Show the current time\n"
        "/weather <city> - Show the weather\n"
        "/quote - Show a random quote\n"
        "\nJust send any message to chat with Claude AI!"
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /echo")
    text = " ".join(context.args) if context.args else "You didn't say anything!"
    await update.message.reply_text(text)


async def time_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /time")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    await update.message.reply_text(f"Current time: {now}")


async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /quote")
    await update.message.reply_text(random.choice(QUOTES))


async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(f"User {update.effective_user.id} triggered /weather")
    city = " ".join(context.args) if context.args else "Singapore"
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"https://wttr.in/{city}?format=3")
    if resp.status_code == 200:
        await update.message.reply_text(resp.text.strip())
    else:
        await update.message.reply_text("Could not fetch weather data.")


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    logger.info(f"User {update.effective_user.id} sent message: {user_message[:50]}")
    try:
        claude_path = os.environ.get("CLAUDE_PATH", "/Users/hearhui/.npm-global/bin/claude")
        env = os.environ.copy()
        env["HOME"] = os.path.expanduser("~")
        env.pop("ANTHROPIC_API_KEY", None)
        system_prompt = (
            "You are hearhui bot, a friendly Telegram assistant. "
            "Reply concisely. Match the language the user writes in."
        )
        proc = await asyncio.create_subprocess_exec(
            claude_path, "-p", user_message,
            "--append-system-prompt", system_prompt,
            "--model", "haiku",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            env=env,
        )
        stdout, stderr = await proc.communicate()
        if proc.returncode == 0 and stdout.decode().strip():
            reply = stdout.decode().strip()
        else:
            logger.error(f"Claude CLI failed: rc={proc.returncode} stderr={stderr.decode()}")
            reply = "Sorry, I couldn't process your message right now."
    except Exception as e:
        logger.error(f"Claude CLI error: {e}")
        reply = "Sorry, I couldn't process your message right now."
    await update.message.reply_text(reply)


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN not set")
        return

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("echo", echo))
    app.add_handler(CommandHandler("time", time_command))
    app.add_handler(CommandHandler("weather", weather))
    app.add_handler(CommandHandler("quote", quote))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    logger.info("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
