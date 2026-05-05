from util.logging import setup_logger

logger = setup_logger(name="hearhui_bot", log_file="logs/bot.log")


def main():
    logger.info("Bot started")
    logger.debug("Debug mode active")
    logger.info("Bot shutting down")


if __name__ == "__main__":
    main()
