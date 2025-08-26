import os
import discord
from dotenv import load_dotenv

import utils.transport
import utils.session
# Load .env file for token
load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")

if not TOKEN:
    raise ValueError("❌ No DISCORD_BOT_TOKEN found. Please set it in .env or environment.")

# Configure bot intents
intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

client = discord.Client(intents=intents)

# --- Events ---
@client.event
async def on_ready():
    print(f'✅ Logged in as {client.user}')
    print(f'Bot is in {len(client.guilds)} guild(s)')
    for guild in client.guilds:
        print(f"   - {guild.name} (id: {guild.id})")

@client.event
async def on_message(message):
    # Ignore own messages
    if message.author == client.user:
        return

    print(f"📩 Message from {message.author}: {message.content}")

    # Respond to mentions
    if client.user.mentioned_in(message):
        await message.channel.send("👋 Hello! I'm your Discord bot. Type `!help` to see commands.")

    # Respond to DMs
    if isinstance(message.channel, discord.DMChannel):
        await message.channel.send("💬 Thanks for messaging me in DM!")

    # --- Simple commands ---
    if message.content.lower() == "ping":
        await message.channel.send("🏓 Pong!")

    elif message.content.lower() == "hello":
        await message.channel.send(f"Hello {message.author.mention}! 👋")

    elif message.content.lower() == "!help":
        help_text = (
            "🤖 **Bot Commands:**\n"
            "`ping` → Pong!\n"
            "`hello` → Greets you.\n"
            "`!help` → Shows this message.\n"
        )
        await message.channel.send(help_text)

client.run(TOKEN)