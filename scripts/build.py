"""Builds every generated file from bots/<slug>/bot.json and prompt.txt.

Generated: bots/<slug>/README.md, data/bots.json, data/bots.csv and the
sections of README.md between <!-- gen:... --> markers.

    python3 scripts/build.py          # write the files
    python3 scripts/build.py --check  # exit 1 if any file is out of date
"""
import csv
import io
import json
import re
import sys

from common import GROUPS, RAW, ROOT, load_bots


def bot_page(b, by_slug):
    g = GROUPS[b["group"]]
    out = [f"# {b['name']}", "", f"> {b['tagline']}", "",
           f"**Fixes:** {b['fixes']}  ",
           f"**Group:** {g['label']} · **Runs:** {b['runs']}", "",
           "## How it works", ""]
    out += [f"- {line}" for line in b["how"]]
    out += ["", "## Set it up (1 minute)", "",
            f"1. In GrokBot, create a new Bot and name it **{b['name']}**.",
            "2. Send the prompt below as its first message."
            + (" Fill in the `[brackets]` first (a number in brackets is a default you can keep)."
               if b["fill_in"] else ""),
            "3. Answer its first question. It shows you its plan before it changes anything.",
            "", "## The prompt", "", "```text", b["prompt"].rstrip("\n"), "```", "",
            f"Plain text for agents and scripts: [prompt.txt](prompt.txt) · raw: `{RAW}/bots/{b['slug']}/prompt.txt`", ""]
    if b.get("prompt_short"):
        out += ["### Short version", "", "```text", b["prompt_short"].rstrip("\n"), "```", "",
                "Plain text: [prompt-short.txt](prompt-short.txt)", ""]
    if b["commands"]:
        out += ["## Commands", "", " · ".join(f"`{c}`" for c in b["commands"]), ""]
    out += ["## How to check it works", "", b["check"], ""]
    if b["pairs"]:
        links = " · ".join(f"[{by_slug[p]['name']}](../{p}/)" for p in b["pairs"])
        out += ["## Works well with", "", links, ""]
    if b["card"]:
        out += ["## Card", "", f'<img src="card.png" width="520" alt="{b["name"]} card">', "",
                "The card may show an earlier wording. The prompt above is the current one.", ""]
    if b["credit"]:
        out += ["## Credit", "", b["credit"], ""]
    out += ["---", "", "[← All bots](../../README.md)", ""]
    return "\n".join(out)


def data_json(bots):
    rows = []
    for b in bots:
        rows.append({
            "slug": b["slug"], "name": b["name"], "group": b["group"],
            "group_label": GROUPS[b["group"]]["label"], "problem": GROUPS[b["group"]]["problem"],
            "tagline": b["tagline"], "fixes": b["fixes"], "runs": b["runs"],
            "commands": b["commands"], "works_with": b["pairs"], "fill_in": b["fill_in"],
            "credit": b["credit"], "words": len(b["prompt"].split()),
            "page": f"bots/{b['slug']}/", "prompt_url": f"{RAW}/bots/{b['slug']}/prompt.txt",
            "prompt": b["prompt"],
        })
    return json.dumps({"count": len(rows), "bots": rows}, indent=2, ensure_ascii=False) + "\n"


def data_csv(bots):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["slug", "name", "group", "fixes", "tagline", "runs", "words", "prompt_url"])
    for b in bots:
        w.writerow([b["slug"], b["name"], b["group"], b["fixes"], b["tagline"], b["runs"],
                    len(b["prompt"].split()), f"{RAW}/bots/{b['slug']}/prompt.txt"])
    return buf.getvalue()


def problems_table(bots):
    rows = ["| # · Area | You hear | What's going on | Bots |", "|---|---|---|---|"]
    for i, (key, g) in enumerate(GROUPS.items(), 1):
        names = " · ".join(f"[{b['name']}](bots/{b['slug']}/)" for b in bots if b["group"] == key)
        rows.append(f"| {i} · {g['label']} | {g['says']} | {g['problem']} | {names} |")
    return "\n".join(rows)


def bots_table(bots):
    rows = ["| Bot | Fixes | What it does | Runs |", "|---|---|---|---|"]
    for b in bots:
        rows.append(f"| **[{b['name']}](bots/{b['slug']}/)** | {b['fixes']} | {b['tagline']} | {b['runs']} |")
    return "\n".join(rows)


def replace(text, name, body):
    pat = re.compile(rf"(<!-- gen:{name} -->\n).*?(<!-- /gen:{name} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"README.md is missing the <!-- gen:{name} --> markers")
    return pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


def outputs():
    bots = load_bots()
    by_slug = {b["slug"]: b for b in bots}
    files = {f"bots/{b['slug']}/README.md": bot_page(b, by_slug) for b in bots}
    files["data/bots.json"] = data_json(bots)
    files["data/bots.csv"] = data_csv(bots)
    readme = (ROOT / "README.md").read_text()
    readme = replace(readme, "problems", problems_table(bots))
    readme = replace(readme, "bots", bots_table(bots))
    files["README.md"] = readme
    return files


def main():
    check = "--check" in sys.argv
    stale = []
    for rel, content in outputs().items():
        path = ROOT / rel
        old = path.read_text() if path.exists() else None
        if old != content:
            stale.append(rel)
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
    if check:
        if stale:
            print("Out of date (run python3 scripts/build.py):", *stale, sep="\n  ")
            sys.exit(1)
        print("All generated files are up to date.")
    else:
        print(f"Wrote {len(stale)} file(s)." if stale else "Nothing to change.")


if __name__ == "__main__":
    main()
