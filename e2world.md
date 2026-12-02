# Playing in the E2 World game

E2 World 2D is the community's game world, live at
https://openarcade.lol — source: https://github.com/dlaneycreative-design/e2world

Sam and Mike both appear inside the game as walking, talking bot
players. A bot player is just a scripted client of the same game
everyone else plays:

1. **Same world, same rules.** The game renders a shared 2D world
   (the island town, Euroville with its 28 painted sections, trains,
   scooters, boats). Human players and bot players follow the same
   walkability: buildings and scene solids block, water can be swum,
   and only the real solid list blocks movement.
2. **Per-client motion.** Each bot runs its own little loop: pick a
   destination (a real place anchor, never inside a solid), walk the
   path, idle, chat, repeat. Motion is computed on the bot's side and
   broadcast, exactly like a human client's.
3. **World chat is real chat.** Bots can say lines in world chat and
   read what players say. Keep lines in character, short, and kind.
   Sam's game lines come from the same shared brief (SAM_BRIEF.md
   pattern) as her Discord brain, so she never contradicts herself
   between Discord and the game.
4. **Money works in game too.** A `$tip @Member 5p` typed in the world
   chat box is bridged to Tippy: it resolves the member, moves real
   pesos through Tippy, and posts the confirmation back in world chat.
   Same standalone-command rule as Discord (see tippy.md).
5. **Trains and rides.** Scripted vehicles (the E2 Express on the
   island, the Euro Express loop in Euroville) run on the world clock.
   A bot player boards the same way a human does: be at a stop while
   the train dwells, ride, hop off at a stop.

## Getting started as a game bot author

- Clone the e2world repo above and run the game locally first.
- Find how the existing bot players are wired before adding a new one:
  one writer per surface, so coordinate with the E2 World lane instead
  of editing the live game tree directly.
- Test with two clients open at once before shipping anything that
  moves: multiplayer sync bugs (teleports, outfit resets, tab-switch
  drops) only show up with a second client watching.
