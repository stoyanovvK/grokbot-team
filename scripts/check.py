"""Checks the repo before every commit and in CI. Python standard library only.

    python3 scripts/check.py
"""
import json
import re
import subprocess
import sys

from common import GROUPS, ORDER, REQUIRED, ROOT

passed, failed = 0, []


def ok(cond, what):
    global passed
    if cond:
        passed += 1
    else:
        failed.append(what)


folders = sorted(p.name for p in (ROOT / "bots").iterdir() if p.is_dir())
ok(sorted(ORDER) == folders, f"bots/ folders {folders} must match ORDER in scripts/common.py")
ok(len(set(ORDER)) == len(ORDER), "ORDER has duplicates")

names = []
for slug in ORDER:
    d = ROOT / "bots" / slug
    meta = json.loads((d / "bot.json").read_text())
    for key in REQUIRED:
        ok(key in meta, f"{slug}: bot.json is missing '{key}'")
    ok(meta.get("slug") == slug, f"{slug}: slug in bot.json must match the folder")
    ok(meta.get("group") in GROUPS, f"{slug}: unknown group {meta.get('group')}")
    ok(all(p in ORDER for p in meta.get("pairs", [])), f"{slug}: 'pairs' names a bot that doesn't exist")
    ok(slug not in meta.get("pairs", []), f"{slug}: a bot can't pair with itself")
    ok(len(meta.get("how", [])) == 3, f"{slug}: 'how' needs exactly 3 lines")
    names.append(meta.get("name"))

    prompt = (d / "prompt.txt").read_text()
    words = len(prompt.split())
    ok(150 <= words <= 800, f"{slug}: prompt has {words} words (keep it 150-800)")
    ok("```" not in prompt, f"{slug}: prompt.txt must not contain code fences")
    ok(prompt.endswith("\n") and not prompt.endswith("\n\n"), f"{slug}: prompt.txt must end with one newline")
    has_brackets = bool(re.search(r"\[(?:what|the end result|goal|city|total|MUST-RUN)[^\]]*\]", prompt))
    ok(has_brackets == meta.get("fill_in"), f"{slug}: 'fill_in' must be true only if the prompt has [brackets] to fill")
    ok((meta.get("card") is not None) == (d / "card.png").exists(), f"{slug}: 'card' and card.png don't match")

ok(len(set(names)) == len(names), "two bots share a name")

# Bot count mentioned in the README and GROKBOT.md must be right.
readme = (ROOT / "README.md").read_text()
ok(f"{len(ORDER)} GrokBots" in readme, f"README.md must say '{len(ORDER)} GrokBots'")

# No tracking parameters, no secrets anywhere.
secret = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|xai-[A-Za-z0-9]{20,})")
for p in ROOT.rglob("*"):
    if p.is_file() and p.suffix in {".md", ".txt", ".json", ".csv", ".py", ".yml"} and ".git" not in p.parts:
        text = p.read_text()
        rel = p.relative_to(ROOT)
        ok("utm_" not in text or p.name == "check.py", f"{rel}: contains a utm_ tracking parameter")
        ok(not secret.search(text), f"{rel}: looks like it contains a secret key")

# Generated files are in sync.
r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--check"], capture_output=True, text=True)
ok(r.returncode == 0, "generated files are out of date: run python3 scripts/build.py\n" + r.stdout)

if failed:
    print(f"{passed} checks passed, {len(failed)} failed:")
    for f in failed:
        print("  ✗", f)
    sys.exit(1)
print(f"✓ {passed} checks passed")
