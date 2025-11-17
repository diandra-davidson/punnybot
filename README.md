# PunnyBot 🎭

A Discord bot that delivers hilarious puns on demand! Built with discord.py using modern slash commands and traditional text commands.

## Features

- 🎭 Random pun delivery via `!pun` or `/pun`
- 🔧 Modular cog architecture for easy expansion
- ⚡ Support for both text and slash commands
- 🎨 Beautiful embedded message formatting

## Setup

### Prerequisites

- Python 3.8 or higher
- A Discord bot token ([Create one here](https://discord.com/developers/applications))

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/punnybot.git
cd punnybot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your bot:
```bash
cp .env.example .env
```

4. Edit `.env` and add your Discord bot token:
```
DISCORD_TOKEN=your_actual_token_here
BOT_PREFIX=!
```

### Running the Bot

```bash
python bot.py
```

The bot will start and you should see a "Logged in as..." message in the console.

## Usage

### Text Commands
- `!pun` - Get a random pun

### Slash Commands
- `/pun` - Get a random pun (appears in Discord's slash command menu)

## Project Structure

```
punnybot/
├── bot.py              # Main bot entry point
├── config.py           # Configuration management
├── cogs/               # Command modules
│   ├── __init__.py
│   └── puns.py         # Pun commands
├── .env                # Environment variables (not in git)
├── .env.example        # Example environment file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Contributing

Feel free to open issues or submit pull requests to add more puns or features!

## License

MIT License - feel free to use this bot for your own Discord server!
