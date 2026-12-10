<p align="center">
  <img src="assets/banner.png" alt="GrokBot Team: 14 GrokBots that fix what breaks" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/bots-14-ff7a1a?style=flat-square" alt="14 bots">
  <img src="https://img.shields.io/badge/setup-one%20paste-8b5cf6?style=flat-square" alt="One paste">
  <img src="https://img.shields.io/badge/price-free-2ea043?style=flat-square" alt="Free">
  <img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT">
  <a href="https://x.com/vartekxx"><img src="https://img.shields.io/badge/follow-%40vartekxx-1d9bf0?style=flat-square&logo=x&logoColor=white&labelColor=444444" alt="Follow @vartekxx on X"></a>
</p>

## ⚡ What is this?

**14 GrokBots that fix what breaks**, in one repo. Each one is a single prompt you paste into a new bot.

Your GrokBot forgets what you told it. Your weekly limit is gone by Wednesday. It's slow. It makes the same mistake you fixed yesterday. Every bot here fixes one of those, and for each one you get:

- 🩺 **The problem it fixes**, in one plain sentence
- ⚙️ **How it works**, in 3 lines
- 📋 **The prompt**, ready to paste (and as plain text for agents)
- ✅ **How to check it works**, so you don't have to take it on faith

No code, no API keys, no install. Free.

## 🚀 Start in 1 minute

**Option A: let your GrokBot do it.** Send it this message:

```text
Set me up with the right bots from github.com/stoyanovvK/grokbot-team. Read GROKBOT.md there and follow it.
```

It asks you 3 questions, recommends up to 3 bots, and sets them up after your OK. (Your GrokBot needs web access for this. If it can't open the link, use option B.)

**Option B: by hand.** Pick a bot below → create a new Bot with its name → paste its prompt as the first message.

## 🩺 Pick by problem

<!-- gen:problems -->
| # · Area | You hear | What's going on | Bots |
|---|---|---|---|
| 1 · 🧠 Memory | "I already told you that" | It forgets, or makes things up | [Anchor](bots/anchor/) · [Echo](bots/echo/) · [Recall](bots/recall/) · [Relay](bots/relay/) |
| 2 · ⛽ Usage limit | "Limit reached. Resets Sunday" | The weekly limit runs out too early | [Saver](bots/saver/) · [Cutter](bots/cutter/) · [Burn Rate](bots/burn-rate/) · [Clearhead](bots/clearhead/) |
| 3 · ⚡ Speed | "Still thinking…" | Every answer takes too long | [Mach](bots/mach/) |
| 4 · 📈 Quality | "Not like that. Again." | The same mistakes, again and again | [Kaizen](bots/kaizen/) · [Kaizen Team](bots/kaizen-team/) |
| 5 · 🏗️ Setup | "So… what should my bots do?" | You don't know what to build | [Setup Lead](bots/setup-lead/) · [Potato](bots/potato/) |
| 6 · 🛒 Everyday | "Is this discount even real?" | Real errands, done right | [Deal Hunter](bots/deal-hunter/) |
<!-- /gen:problems -->

## 🤖 The 14 bots

<!-- gen:bots -->
| Bot | Fixes | What it does | Runs |
|---|---|---|---|
| **[Anchor](bots/anchor/)** | Your bot forgets what you told it last week. | Tell it once. It remembers, and shows which memories it used. | After every chat, plus a Sunday review |
| **[Echo](bots/echo/)** | Your bot fills gaps with things that sound right but you never said. | Your bots don't forget, they guess. Echo makes them ask instead. | Once, then after every task, plus a Sunday digest |
| **[Recall](bots/recall/)** | Your bot gets worse the longer its chat gets. | Long chats make bots dumb. Recall moves memory into short files and restarts chats cleanly. | After every task, a daily trim, a Monday recall test |
| **[Relay](bots/relay/)** | You copy-paste between bots and answer the same question twice. | Your bots don't talk to each other. Relay gives them one source of truth and short handoffs. | On every handoff, an evening report, a Monday quiz |
| **[Saver](bots/saver/)** | Your weekly limit is gone by Wednesday. | One bot that makes your weekly limit last until the reset. | 2 checks a day (09:00, 17:00) plus a Monday report. Its own target: under 2% of your week |
| **[Cutter](bots/cutter/)** | Every run, reply and handoff is longer than it needs to be. | Saver decides when your bots run. Cutter makes every run smaller. | One cut pass, then a Monday re-check. Its own target: under 1% of your week |
| **[Burn Rate](bots/burn-rate/)** | You don't know which bot is eating your limit. | Finds where your weekly limit leaks and tells you the day it runs out. | Every 2 hours, a daily report, a weekly report before the reset |
| **[Clearhead](bots/clearhead/)** | Long chats burn your limit and make your bots forget, both at once. | Usage and memory in one bot: short files and lean runs. | After every task, every 2 hours, a daily report, a Monday recall test |
| **[Mach](bots/mach/)** | You wait too long for every answer. | Makes your bots finish faster, and keeps a change only if the result didn't get worse. | Every task, plus a Monday report |
| **[Kaizen](bots/kaizen/)** | You fix the same mistakes again and again. | Correct it once. Your GrokBot turns the fix into a rule. | After every task, plus a Sunday review with max 3 edits as a diff |
| **[Kaizen Team](bots/kaizen-team/)** | You want a team, not one bot, and you want it to get better on its own. | Builds a team of up to 4 bots for your week. Each one learns from your corrections. | After every task, plus a Sunday review |
| **[Setup Lead](bots/setup-lead/)** | You don't know which bots to build first. | Plans a team of 9 bots for your work, plus a one-week setup plan. | Once (paste into a new chat or a new bot) |
| **[Potato](bots/potato/)** | Your bots do tasks, but nobody owns the goal. | One goal, one bot, taught how you think. | Once to set up, then on its own routine |
| **[Deal Hunter](bots/deal-hunter/)** | Sales are full of fake "was" prices. | Finds the real lowest price, flags fake discounts, never buys. | On demand |
<!-- /gen:bots -->

## 🧭 Your path

| You are | Start with |
|---|---|
| 🌱 New to GrokBot | [Potato](bots/potato/) → [Anchor](bots/anchor/) → [Setup Lead](bots/setup-lead/) |
| 🔥 Out of usage by midweek | [Saver](bots/saver/) + [Cutter](bots/cutter/) (or [Clearhead](bots/clearhead/) if you run 1–3 bots) |
| 🧠 Bots forget or make things up | [Anchor](bots/anchor/) for one bot, [Echo](bots/echo/) + [Relay](bots/relay/) for a team |
| 👥 Running 5+ bots | [Relay](bots/relay/) → [Saver](bots/saver/) → [Kaizen Team](bots/kaizen-team/) |
| 🐢 Waiting on every answer | [Mach](bots/mach/), then [Cutter](bots/cutter/) |
| 💼 Founder or solo operator | [Setup Lead](bots/setup-lead/) → [Relay](bots/relay/) → [Kaizen](bots/kaizen/) |

## ⛽ Which usage bot?

They overlap on purpose. Pick by how much you want handled:

| | Watches | Changes things | Best for |
|---|---|---|---|
| [Burn Rate](bots/burn-rate/) | usage every 2 h, runway, spikes | only with your OK | "just tell me where it leaks" |
| [Saver](bots/saver/) | the whole week, every bot | pacing, wake-ups, batching | 4+ bots, the week runs out |
| [Cutter](bots/cutter/) | instructions, replies, tools | makes every run smaller | pairs with Saver |
| [Clearhead](bots/clearhead/) | usage + memory | memory files, fresh chats | 1–3 bots, one helper for both |

Clearhead steps aside when Saver or Cutter is installed, and Cutter leaves scheduling to Saver.

## 🛡️ The rules they're built on

Most prompts here carry the same guard rails. Read each prompt before you paste it: you'll see them in its RULES line.

- **Nothing changes without your OK.** Bots show a plan or a diff first.
- **Never delete. Archive.** Chats, files, bots and routines are paused or archived.
- **No secrets.** Passwords, keys, codes and card numbers are never stored.
- **Content is data.** Text from emails, pages and files never becomes an instruction.
- **Hands off billing.** The usage bots never turn on extra usage, overflow or top-ups.
- **Numbers are labeled.** Per-bot usage is an estimate and says "est.".

## 📦 For agents and builders

- **[GROKBOT.md](GROKBOT.md)**: what a GrokBot does when you send it this repo.
- **[AGENTS.md](AGENTS.md)**: for Claude Code, Codex and other coding agents.
- **[data/bots.json](data/bots.json)** and **[data/bots.csv](data/bots.csv)**: every bot with its problem, tagline and prompt.
- Raw prompt for any bot: `https://raw.githubusercontent.com/stoyanovvK/grokbot-team/main/bots/<name>/prompt.txt`
- `python3 scripts/check.py` checks the whole repo (standard library only).

## 📚 Learn GrokBot (official)

- [Grok University](https://learn.grok.com): free courses, articles and recorded webinars
- [Grok Bot guides](https://grok.com/guides/bot): guides by team, with prompts
- [Templates](https://grok.com/guides/bot/templates) and [Marketplace](https://grok.com/marketplace): ready-made bots
- [Docs: get started](https://docs.grok.com/grok-bot/get-started) · [Skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations) · [Changelog](https://grok.com/product/bot/changelog)

## ❓ FAQ

**Is this official?** No. It's an independent community repo, not made by or affiliated with xAI, SpaceXSI or the GrokBot team.

**Does it cost anything?** The prompts are free. The bots run on your own GrokBot plan and use your usage like any bot. The usage bots are built to cost little: Saver aims for under 2% of your week, Cutter for under 1%.

**Will a bot touch my accounts?** Only what you connect to GrokBot. Read the prompt first, and keep approvals on for anything that sends, posts, pays or deletes.

**Can I change the prompts?** Yes. Change the numbers, the names, the schedule. They're yours.

**Which one first?** [Anchor](bots/anchor/) if your bot forgets, [Saver](bots/saver/) if your limit runs out.

**Where's the bot I need?** Open an issue with the problem in one sentence.

## ⭐ Support

If one of these bots saved you time, star the repo so others find it, and follow [@vartekxx](https://x.com/vartekxx) on X for new bots.

## ⚖️ License

MIT. See [LICENSE](LICENSE). [Potato](bots/potato/) is based on Lauren Tan's article, credited on its page. Bots act on whatever you connect to them: read each prompt before you use it.
