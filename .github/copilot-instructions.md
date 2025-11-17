# Discord Bot Project - AI Agent Instructions

## Project Architecture

This is a Discord bot built with `discord.py` using the commands extension and cog architecture.

**Core Files:**
- `bot.py` - Main entry point with bot initialization, event handlers, and cog loader
- `config.py` - Environment-based configuration using `python-dotenv`
- `cogs/` - Modular command groups (general, moderation)

## Bot Configuration

Bot settings are loaded from environment variables via `.env` file:
- `DISCORD_TOKEN` (required) - Bot authentication token
- `BOT_PREFIX` (optional, default: `!`) - Command prefix

Configuration validation happens at import time in `config.py` - missing `DISCORD_TOKEN` raises `ValueError`.

## Discord.py Patterns

**Intents:** Bot uses `discord.Intents.default()` with `message_content=True` and `members=True` enabled. Always specify required intents when adding features that need them.

**Cog Loading:** Cogs are loaded asynchronously in `load_cogs()` before bot start. Reference: `bot.py` lines 28-35. New cogs must be added to the `cogs` list and placed in `cogs/` directory.

**Error Handling:** Global error handler in `on_command_error` catches `CommandNotFound` and `MissingRequiredArgument`. Extend this for custom error types.

## Development Workflow

**Running the bot:**
```bash
python bot.py
```

**Dependencies:** Install discord.py and python-dotenv (standard for this project).

**Environment Setup:** Create `.env` file with `DISCORD_TOKEN=your_token_here` before running.

## Code Conventions

- Use `async`/`await` for all Discord operations (required by discord.py)
- Event handlers: `@bot.event` decorator on async functions
- Commands in cogs: Use `@commands.command()` decorator within `commands.Cog` subclasses
- Bot lifecycle: Main entry uses `asyncio.run(main())` with context manager pattern (`async with bot:`)
- Error messages sent to Discord channel via `ctx.send()`, debug info to console via `print()`

## Rate Limits

Discord's API has a global rate limit of **50 requests per second** across most endpoints. The discord.py library handles rate limiting automatically, but be mindful when:
- Sending bulk messages or reactions
- Iterating through large member lists
- Making rapid API calls in loops

Use built-in methods like `bulk_delete()` and respect the library's rate limit handling.

## Adding New Features

**New Commands:** Create cogs in `cogs/` directory, inherit from `commands.Cog`, register in `load_cogs()` list.

**New Intents:** Add to `intents` object in `bot.py` if accessing guilds, reactions, voice states, etc.

**New Config:** Add to `config.py` with `os.getenv()`, use descriptive variable names, consider validation.
