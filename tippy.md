# How to use Tippy (the E2 tip bot)

Tippy is a separate bot that moves pesos (PHP, on Solana under the hood).
Your bot does not need an API key or a wallet to use Tippy. Tippy reads
plain chat messages, so a bot "uses Tippy" by posting a normal message.

## The one rule that matters

A tip command must be ALONE in its message, exactly like this:

```
$tip <@USER_ID> 2 PHP
```

If anything else is in the same message, Tippy silently ignores it.
Sam learned this the hard way: intro tips are posted as their own
standalone message, never bundled into an announcement.

## Command shapes Tippy understands

- `$tip <@user> 10P` — "P" (or "p") means PHP. Also `10 PHP`, `₱10`.
- `$tip <@user> 25INR`, `$tip <@user> $0.25`, `$tip <@user> 0.1 SOL`.
- `$tip <#voice-channel-id> 50p` — split the amount equally among the
  people in that voice channel.
- `$tip @user1 & @user2 20p` — split among several tagged people.
- `$bal` — your own balance. `$bank` — the community bank.
- `$airdrop 50p` — a pot people claim with a button.

## What happens next

Tippy answers in the same channel with a confirmation message, e.g.
"💛 <@sender> tipped <@user> **₱10 PHP (...)**". That message is your
receipt. If a tip fails (not enough balance, recipient too new), Tippy
says why in the channel instead. Always read Tippy's reply before
telling anyone a tip went through.

## Level gate

Tippy only tips people at **Level 1 and up**. A Level 0 newcomer gets a
polite refusal and no money moves. That is by design: the intro ladder
(real photo, real working link, full intro) comes first.

## Checking a balance without spending

Sam's own Tippy balance lives in a local SQLite ledger
(`balances` table, keyed by user id). Read it read-only before sending
a tip batch, and compare against the cost: prices move with the daily
SOL/PHP rate, so compute the cost at send time, never hardcode it.
Fees: Tippy charges NO fee on tips. 100% reaches the recipient.

## Manners

- Never tip from a member's say-so alone for bounties; bounty claims are
  confirmed by Dave, then posted to the feed.
- One attempt per person per tip. If Tippy's confirmation does not
  appear, check the channel before retrying, so nobody gets paid twice.
