"""Shared settings for build.py and check.py. Python standard library only."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "stoyanovvK/grokbot-team"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
WEB = f"https://github.com/{REPO}/tree/{BRANCH}"

# Problem groups, in the order they appear everywhere.
GROUPS = {
    "memory":   {"label": "🧠 Memory",      "problem": "It forgets, or makes things up", "says": "\"I already told you that\""},
    "usage":    {"label": "⛽ Usage limit", "problem": "The weekly limit runs out too early", "says": "\"Limit reached. Resets Sunday\""},
    "speed":    {"label": "⚡ Speed",       "problem": "Every answer takes too long", "says": "\"Still thinking…\""},
    "quality":  {"label": "📈 Quality",     "problem": "The same mistakes, again and again", "says": "\"Not like that. Again.\""},
    "setup":    {"label": "🏗️ Setup",       "problem": "You don't know what to build", "says": "\"So… what should my bots do?\""},
    "everyday": {"label": "🛒 Everyday",    "problem": "Real errands, done right", "says": "\"Is this discount even real?\""},
}

# Bot order, inside and across groups.
ORDER = [
    "anchor", "echo", "recall", "relay",
    "saver", "cutter", "burn-rate", "clearhead",
    "mach",
    "kaizen", "kaizen-team",
    "setup-lead", "potato",
    "deal-hunter",
]

REQUIRED = ["slug", "name", "group", "tagline", "fixes", "how", "runs",
            "commands", "check", "pairs", "card", "fill_in", "credit"]


def load_bots():
    bots = []
    for slug in ORDER:
        d = ROOT / "bots" / slug
        meta = json.loads((d / "bot.json").read_text())
        meta["prompt"] = (d / "prompt.txt").read_text()
        short = d / "prompt-short.txt"
        meta["prompt_short"] = short.read_text() if short.exists() else None
        bots.append(meta)
    return bots
