"""
Starter bot: a Discord bot built the way Sam is built.

Pattern (this is the whole trick):
  1. This gateway bot stays online, greets people, and LOGS everything it
     should think about to inbox.log (one JSON object per line).
  2. A separate "brain" (a scheduled job, see brain.md) reads inbox.log,
     writes real replies, and posts them through the Discord REST API.
  The gateway bot never calls a paid AI API. The brain does the thinking.

Setup:
  pip install -r requirements.txt
  cp .env.example .env   # then put your bot token in .env
  python3 bot.py

Discord developer portal checklist (Sam's README has the long version):
  - Create an application, add a Bot user.
  - Turn ON the privileged intents: Server Members + Message Content.
  - Invite with scopes: bot + applications.commands,
    permissions integer 126016 (View Channel, Send Messages, Manage
    Messages, Add Reactions, Embed Links, Attach Files, Read History).
"""
import json
import os
import datetime
import discord
from discord.ext import commands

# ---------- config (everything site-specific lives in .env) ----------
def load_env(path=".env"):
    env = {}
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    return env

ENV = load_env()
TOKEN = ENV.get("DISCORD_BOT_TOKEN", "")
GUILD_ID = int(ENV.get("GUILD_ID", "0") or 0)
WELCOME_CHANNEL_ID = int(ENV.get("WELCOME_CHANNEL_ID", "0") or 0)
BOT_NAME = ENV.get("BOT_NAME", "SamClone")
INBOX_LOG = ENV.get("INBOX_LOG", "inbox.log")

intents = discord.Intents.default()
intents.members = True          # privileged: Server Members intent
intents.message_content = True  # privileged: Message Content intent

bot = commands.Bot(command_prefix="!", intents=intents)


def log_event(event: dict):
    """Append one JSON line to inbox.log. The brain reads this file."""
    event["ts"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(INBOX_LOG, "a") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


@bot.event
async def on_ready():
    print(f"{BOT_NAME} ready as {bot.user} ({bot.user.id})")


@bot.event
async def on_member_join(member):
    log_event({"kind": "member_join", "user": member.name, "id": str(member.id)})
    if WELCOME_CHANNEL_ID:
        ch = bot.get_channel(WELCOME_CHANNEL_ID)
        if ch:
            await ch.send(
                f"welcome to E2, {member.mention} 💛 "
                "want us to make you a free website here? "
                "click the button and I will build it for you"
            )


@bot.event
async def on_message(message):
    # never react to bots (including yourself and Tippy)
    if message.author.bot:
        return
    mentioned = bot.user in message.mentions
    is_dm = message.guild is None
    if mentioned or is_dm:
        # 1. log it for the brain
        log_event({
            "kind": "task_request" if mentioned else "message",
            "channel": str(message.channel),
            "channel_id": str(message.channel.id),
            "author": message.author.name,
            "author_id": str(message.author.id),
            "message_id": str(message.id),
            "content": message.content,
        })
        # 2. leave a light placeholder ack so the person feels heard.
        #    The brain deletes this ack when it posts the real reply.
        await message.channel.send("ooh, good one, let me think on that 💛")
    await bot.process_commands(message)


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("DISCORD_BOT_TOKEN missing from .env")
    bot.run(TOKEN)
