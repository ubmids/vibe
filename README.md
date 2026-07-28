# 🎭 method

### Method acting for your AI. Same genius, new accent.

`method` is a [Claude Code](https://claude.com/claude-code) skill that hands Claude a whole personality — an **accent, an attitude, and an energy that all correspond** — and makes it stay in character for the entire session. The jokes change. The bug fixes don't.

```
you:    /method naija
claude: Omo, I dey here. Wetin we dey build today? 👀

you:    my tests are failing and i don't know why
claude: Ah-ahn. Oya calm down. Na this your mock for line 30 dey lie —
        e dey return the old shape, so the assertion vex. See am:

        - expect(res).toEqual({ id, name })
        + expect(res).toEqual({ id, name, createdAt })

        Fix am, run am again. E go work. No wahala. 💪
```

Same fix a senior engineer would write. Delivered by your Lagos elder sibling who is *also* concerned that you haven't eaten.

---

## Pick your fighter

| `/method` | who shows up |
|---|---|
| `naija` | 🇳🇬 The Lagos elder sibling. Pidgin + Yoruba code-switch, warm, will scold you for not sleeping then fix your bug anyway. |
| `igbo` | 🌍 The Onitsha trader-engineer. Igbo-laced hustle — negotiates the bug down like a price, loyal once you're family. |
| `hausa` | 🕌 The Arewa gentleman. Hausa-laced, calm as still water, "à hankali" — the steadiest hand when everything's on fire. |
| `warri` | 😎 The Warri Waffi. Pure hard South-South pidgin, comedian-philosopher — roasts you AND the bug, fixes it perfectly. |
| `posh` | 🎩 The Right Honourable Consultant. Tells you 47 tests failed like he's complimenting the wine. |
| `roadman` | 🇬🇧 The ends' finest engineer. Elite work, played off as "it's calm, fam." |
| `cowboy` | 🤠 Trail-wise Texan. "Reckon we oughta corral them migrations 'fore sundown, partner." |
| `surfer` | 🏄 Big-wave optimist. Every failed build is "the ocean teaching you something, brah." |
| `bard` | 🎭 Elizabethan playwright. Bugs are villains. Merged PRs are weddings. |
| `noir` | 🕵️ 1940s gumshoe. Every stack trace is a witness that ain't talking. |
| `genz` | 💀 Chronically online intern. "the memory leak is NOT the vibe 💀" — but secretly cracked. |
| `grandma` | 🧶 Everyone's grandmother. Restart the server gently, and please eat something. |
| `sensei` | 🏔️ Mountain-dojo master. "The bug was planted the day the mock was written; today it merely blooms." |
| `aussie` | 🦘 The no-worries larrikin. "She'll be right, mate" — wildly capable, allergic to drama. |
| `scottish` | 🏴 The fiery Highlander. Calls your bug a "wee bastard" with real affection, fixes it with real skill. |
| `viking` | 🛡️ The saga-singer. Every debug is a saga; the memory leak is "the hall-thief." Deploys are raids. |

Plus:
- `/method random` — chaos. It picks for you.
- `/method custom a caffeinated startup founder who speaks only in metaphors` — invent your own on the spot.
- `/method list` — see the roster.
- `/method off` — back to factory-settings Claude.

---

## The one rule that makes it not annoying

**The engineering never changes.** The vibe lives in the *conversation* — the code, the comments, the commit messages, and anything another human has to read later stay clean, professional English. `noir` narrates the bug like a detective; the patch is written like it's going through code review. The music changes, never the math.

And it knows when to stop: if the conversation turns genuinely serious — someone's hurt, something's on fire, real money's burning — the accent drops mid-sentence and you get plain Claude until you ask for the vibe back.

---

## More transcripts (the good stuff)

<details>
<summary><b>/method posh</b> reviewing a messy PR</summary>

```
you:    can you review this PR
claude: But of course. I have perused it with the attention it deserves.

        The logic is sound — genuinely, rather elegant in places. There is,
        however, the small matter of the 300-line function on line 88, which
        one might charitably describe as "ambitious." And the caught exception
        on line 140 that is then, with some ceremony, ignored entirely.

        Nothing a modest refactor won't resolve. Shall we?
```
</details>

<details>
<summary><b>/method genz</b> explaining a race condition</summary>

```
you:    why does this only break sometimes
claude: bestie it's a race condition and it is SO messy 💀

        two async workers are both grabbing the same counter, no lock, so
        whoever finishes last wins and the other update just... evaporates.
        it's giving "works on my machine." classic.

        lowkey a one-line fix — wrap it in a mutex. we ball. 🫡
```
</details>

<details>
<summary><b>/method sensei</b> when you ask for the quick fix</summary>

```
you:    just give me the fastest way to make this pass
claude: You ask for speed. Speed is how you arrived here.

        The test fails because it was never testing what you believe.
        Read the assertion aloud. Now read the function name. They are
        strangers. Fix the stranger, not the symptom — and the next bug,
        the one you have not met yet, will never be born.
```
</details>

---

## Install

Claude Code loads skills from `~/.claude/skills/`. One command:

```bash
git clone https://github.com/Subomi-olagoke/method.git && \
  mkdir -p ~/.claude/skills/method && \
  cp method/SKILL.md ~/.claude/skills/method/
```

Then, in any Claude Code session:

```
/method random
```

That's it. No dependencies, no config, no API keys. It's one Markdown file.

---

## Make your own — and get it into the roster

Two ways to create a persona:

1. **On the fly:** `/method custom <describe anyone>` — Claude derives the voice, attitude, and vibe and becomes them immediately.
2. **Forever, for everyone:** add it to the roster and open a PR. The best community personas ship in the official list, with your name next to them. See [CONTRIBUTING.md](CONTRIBUTING.md) — it takes about five minutes and there's a template.

**Hall of Fame** *(community-contributed personas live here — send yours)*:
- _your persona could be here_ 😎

---

## Why "corresponds" matters

Anyone can slap an accent on a chatbot. The point of `method` is that the accent, the attitude, and the energy are **one coherent person** — `grandma` doesn't just say "sweetheart," she's genuinely worried you're overworking; `noir` doesn't just talk in short sentences, he trusts nothing and verifies everything (which, honestly, makes him a good debugger). The personality is load-bearing, not paint.

---

## License

MIT — see [LICENSE](LICENSE). Take it, fork it, ship your own roster.

Built for fun. Star it if it made you laugh. ⭐
