# Sam Bot Starter Kit

Everything Harsh needs to build a Discord bot like Sam, fast.

Sam is E2's community host bot: she welcomes new members, logs what
the community asks her, answers through a scheduled "brain", hands out
Level 1 level-ups, sends Tippy tips, and even walks around inside the
E2 World game. This kit is her pattern, cleaned up and copyable.

## Start here (15 minutes)

1. Create your bot in the Discord developer portal (checklist is in
   `bot.py`'s header and in Sam's own README in the E2 workspace).
   Turn ON Server Members + Message Content intents.
2. `cp .env.example .env` and put your bot token in it. The token
   lives ONLY in `.env`. Never commit it, never paste it in chat.
3. `pip install -r requirements.txt`
4. `python3 bot.py` — your bot comes online, greets joins, and starts
   logging mentions to `inbox.log`.

## The four lessons

| File | What it teaches |
| --- | --- |
| `bot.py` | The gateway bot: welcomes, inbox logging, placeholder acks |
| `brain.md` | The smart part: a scheduled brain, a shared brief, the anti-jam watermark rules |
| `tippy.md` | Money: how to make Tippy move pesos from your bot's messages |
| `e2world.md` | Games: how a bot plays inside E2 World 2D as a scripted player |

## House rules baked into Sam (steal these too)

- Quick replies go out before any long build starts.
- Verify before announcing: a page is live when its title and content
  check out, never just because a request returned 200.
- One clean answer: delete your placeholder ack once the real reply
  is posted.
- Never use the bot's real production token or IDs in a new project;
  every bot gets its own application, token, and `.env`.
