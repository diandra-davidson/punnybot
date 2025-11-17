import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Discord bot token
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Bot configuration
BOT_PREFIX = os.getenv('BOT_PREFIX', '!')
BOT_DESCRIPTION = 'A Discord bot built with discord.py'

# OpenAI configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Daily pun configuration
DAILY_PUN_CHANNEL_ID = os.getenv('DAILY_PUN_CHANNEL_ID')
DAILY_PUN_TIME = os.getenv('DAILY_PUN_TIME', '09:00')  # Format: HH:MM

# Validate required environment variables
if not DISCORD_TOKEN:
    raise ValueError("DISCORD_TOKEN environment variable is required. Please set it in your .env file.")
