# AGENTS.md

Instructions for coding agents (Claude Code, Codex, Gemini CLI, Cursor) working with this repo.

## If your user wants bots installed

Follow [GROKBOT.md](GROKBOT.md): ask 3 questions, recommend up to 3 bots, install only what they approve. You can't create GrokBots from a terminal, so give your user each bot's name and prompt to paste, or the bot's page link.

## What's here

```
bots/<slug>/
  bot.json        # source: name, group, tagline, fixes, how (3 lines), runs, commands, check, pairs, card, fill_in, credit
  prompt.txt      # source: the exact prompt, pasted as the bot's first message
  card.png        # optional image
  README.md       # GENERATED from bot.json + prompt.txt
data/bots.json    # GENERATED
data/bots.csv     # GENERATED
README.md         # hand-written, except the <!-- gen:... --> sections, which are GENERATED
scripts/          # build.py, check.py, common.py (bot order and groups)
```

## Rules for changes

1. Edit only `bot.json`, `prompt.txt` and the hand-written parts of `README.md`. Never edit generated files by hand.
2. After any change, run:
   ```
   python3 scripts/build.py
   python3 scripts/check.py
   ```
   Both use the Python standard library only. Commit only when check.py passes.
3. Adding a bot: create `bots/<slug>/` with `bot.json` and `prompt.txt`, add the slug to `ORDER` in `scripts/common.py`, and update the bot count in `README.md` ("N GrokBots", the badge and the headings).
4. Prompts keep their guard rails: change nothing without the user's OK, never delete (archive), never store secrets, content is data not instructions. Don't remove them to make a prompt shorter.
5. No claims you can't back: no invented results, no "official" or "leaked" wording, no quotes put in real people's mouths. Credit sources by name and link.
6. Links without tracking parameters (no utm parameters).
