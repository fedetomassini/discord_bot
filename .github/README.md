# Your Discord Bot

A basic start discord bot built with **discord.py** using the new slash
command system (`app_commands`).\

------------------------------------------------------------------------

## 🚀 Features

-   Slash Commands (no legacy prefix commands)
-   Guild-specific command sync for instant updates
-   User information command
-   Server information command
-   Latency checker
-   Dice rolling utility
-   Avatar viewer
-   Echo command
-   Embed-based rich responses
-   Environment variable configuration

------------------------------------------------------------------------

## 🧠 Tech Stack

-   Python 3.10+
-   discord.py (app_commands)
-   python-dotenv

------------------------------------------------------------------------

## 📦 Installation

### 1. Clone the repository

``` bash
git clone https://github.com/yourusername/discord-bot.git
cd discord-bot
```

### 2. Install dependencies

``` bash
pip install discord.py python-dotenv
```

### 3. Create a .env file

Create a `.env` file in the root directory:

    DISCORD_TOKEN=your_bot_token_here
    DISCORD_GUILD_ID = your_discord_guild_id_here

------------------------------------------------------------------------

## ▶️ Running the Bot

``` bash
python main.py
```

If successful, you should see:

    Working as BOT_NAME

------------------------------------------------------------------------

## 📚 Available Commands

### /ping

Shows the bot latency.

### /userinfo

Displays information about a selected user.

### /serverinfo

Displays information about the current server.

### /say

Makes the bot repeat a message.

### /roll

Rolls a dice with a configurable number of sides (default: 6).

### /avatar

Displays a user's avatar.

------------------------------------------------------------------------

## 🏗 Project Structure

    .
    ├── main.py
    ├── .env
    └── README.md

------------------------------------------------------------------------

## 🔐 Security Notes

-   Never commit your `.env` file.
-   Never expose your bot token.
-   If your token leaks, regenerate it immediately in the Discord
    Developer Portal.