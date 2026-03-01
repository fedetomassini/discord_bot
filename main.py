from typing import Final
import os
import random
from datetime import datetime
from dotenv import load_dotenv
import discord
from discord import app_commands

load_dotenv()
TOKEN: Final[str] = os.getenv("DISCORD_TOKEN", "")
GUILD_ID: Final[str] = os.getenv("DISCORD_GUILD_ID", "")

class MyClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)

    async def on_ready(self):
        print(f"Working as {self.user}")


client = MyClient()


# ping
@client.tree.command(name="ping", description="Shows bot latency")
async def ping(interaction: discord.Interaction):
    latency = round(client.latency * 1000)
    await interaction.response.send_message(f"Pong 🏓 `{latency}ms`")


# User info
@client.tree.command(name="userinfo", description="Shows user info")
async def userinfo(interaction: discord.Interaction, user: discord.User | None = None):
    user = user or interaction.user

    embed = discord.Embed(
        title=f"User Info - {user}",
        color=discord.Color.blue(),
        timestamp=datetime.utcnow()
    )

    embed.set_thumbnail(url=user.display_avatar.url)
    embed.add_field(name="ID", value=user.id, inline=False)
    embed.add_field(name="Account Created", value=user.created_at.strftime("%Y-%m-%d"), inline=True)

    if interaction.guild:
        member = interaction.guild.get_member(user.id)
        if member:
            embed.add_field(
                name="Joined Server",
                value=member.joined_at.strftime("%Y-%m-%d"),
                inline=True
            )

    await interaction.response.send_message(embed=embed)


# Server info
@client.tree.command(name="serverinfo", description="Shows server info")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild

    embed = discord.Embed(
        title=f"Server Info - {guild.name}",
        color=discord.Color.green(),
        timestamp=datetime.utcnow()
    )

    embed.add_field(name="Server ID", value=guild.id, inline=False)
    embed.add_field(name="Members", value=guild.member_count, inline=True)
    embed.add_field(name="Created At", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)

    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)

    await interaction.response.send_message(embed=embed)


# Repeat message
@client.tree.command(name="say", description="Make the bot say something")
async def say(interaction: discord.Interaction, message: str):
    await interaction.response.send_message(message)


# Dice
@client.tree.command(name="roll", description="Roll a dice (default d6)")
async def roll(interaction: discord.Interaction, sides: int = 6):
    if sides <= 1:
        await interaction.response.send_message("Dice must have at least 2 sides.")
        return

    result = random.randint(1, sides)
    await interaction.response.send_message(f"🎲 You rolled: `{result}` (1-{sides})")

# Avatar
@client.tree.command(name="avatar", description="Show user's avatar")
async def avatar(interaction: discord.Interaction, user: discord.User | None = None):
    user = user or interaction.user
    embed = discord.Embed(title=f"{user}'s Avatar", color=discord.Color.purple())
    embed.set_image(url=user.display_avatar.url)
    await interaction.response.send_message(embed=embed)


client.run(TOKEN)