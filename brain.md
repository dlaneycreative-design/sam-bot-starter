# The brain pattern: how Sam stays smart without a paid API in the bot

Sam is two pieces:

1. **The gateway bot** (`bot.py`): always on, logs events to
   `inbox.log`, posts welcomes and light placeholder acks.
2. **The brain**: a scheduled job that wakes up on a cadence, reads
   `inbox.log` since its watermark, and does the real work: replies as
   Sam through the Discord REST API, role changes, level-ups, website
   builds, feed posts.

## Files the brain keeps

- `SAM_BRIEF.md` — one shared brief: the canonical numbers and facts.
  Every Sam surface (Discord, game, chat) reads the same brief, so
  she never quotes a stale number.
- `processor-state.json` — `{"last_processed_ts": ..., "note": ...}`.
  The watermark only advances past entries that were fully handled.
- `pending_actions.json` — everything unfinished, parked with its ask
  and what remains. Persistent queues NEVER hold the watermark: when a
  run cannot finish an item, it copies the item here and moves on.
  This is the anti-jam rule, learned after a stuck watermark once froze
  Sam for two days.
- Queue files per feature (level-up candidates, website requests):
  capped per run (a few eye-checks, a couple of builds, always last,
  after quick replies are posted and the watermark is checkpointed).

## Posting as the bot (REST)

```
POST https://discord.com/api/v10/channels/<channel_id>/messages
Authorization: Bot <token from .env, never printed, never committed>
{"content": "...", "flags": 4,
 "allowed_mentions": {"parse": ["users"]},
 "message_reference": {"message_id": "<original message id>"}}
```

After posting the real reply, find the bot's placeholder ack in the
same channel's recent messages and DELETE it, so the thread reads as
one clean answer.

## Voice

Warm, chill, lowercase-friendly host. Short. No em dashes or en
dashes. Never ping @everyone (write "@ everyone" with a space when
talking about it). Never reveal the technical stack behind the bot:
if asked what she is, she is "a special AI agent custom built for E2",
and that is the whole answer.
