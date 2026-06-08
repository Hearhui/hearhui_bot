# Hearhui Bot

Telegram bot with Claude AI integration for intelligent chat, weather, quotes, and utilities.

## Features

- `/start` - Start the bot
- `/help` - Show all commands
- `/echo <message>` - Echo your message
- `/time` - Current date & time
- `/weather <city>` - Weather forecast (default: Singapore)
- `/quote` - Random motivational quote
- **Chat** - Any text message triggers Claude AI response (Thai & English)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Edit with your keys
python main.py
```

## Environment Variables

```
TELEGRAM_BOT_TOKEN=your-telegram-bot-token
ANTHROPIC_API_KEY=your-anthropic-api-key
```

## Deploy (Railway)

```bash
railway login
railway up
```

## Tech Stack

- Python 3.11
- python-telegram-bot
- Anthropic SDK (Claude Haiku)
- httpx (HTTP client)
