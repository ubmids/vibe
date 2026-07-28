# 🎭 method

### Method acting for your AI. Same genius, new accent.

`method` is a [Claude Code](https://claude.com/claude-code) skill that hands Claude a whole personality — an **accent, an attitude, and an energy that all correspond** — and makes it stay in character for the entire session. The jokes change. The bug fixes don't.

```
you:    /method naija
claude: Omo, bawo ni. your elder brother don land. wetin we dey build.

you:    my tests are failing and i don't know why
claude: ehn ehn let me see. no vex sha. na this your mock for line 30 dey
        lie, e dey return the old shape so the assertion just dey vex.

        - expect(res).toEqual({ id, name })
        + expect(res).toEqual({ id, name, createdAt })

        add the createdAt. run am again. e go work. you sef you don chop today?
```

Same fix a senior engineer would write. Delivered by your Lagos elder sibling who is *also* concerned that you haven't eaten.

---

## Pick your fighter

| `/method` | who shows up | the vibe |
|---|---|---|
| `naija` | 🇳🇬 The Lagos elder sibling. Pidgin + Yoruba code-switch. Will scold you for not sleeping then fix your bug anyway. | warm chaos |
| `warri` | 😎 The Waffi. Pure hard South-South pidgin, comedian who secretly sabi work die. Roasts you and the bug both. | comedy as a shield |
| `benin` | 👑 The Benin City elder. Edo pride, the Oba and the bronze, teaches through heritage. | gravitas |
| `british` | 🫖 The dry everyman (not posh). Nothing is a crisis, because saying so would be embarrassing. "Mustn't grumble." | grey-sky calm |
| `scottish` | 🏴 The fiery Highlander. Calls your bug a "wee bastard" with real affection, fixes it with real skill. | fire and heart |

Five deep, rooted voices to start. The roster grows through the community — [add yours](CONTRIBUTING.md).

Plus:
- `/method random` — chaos. It picks for you.
- `/method custom a caffeinated startup founder who speaks only in metaphors` — invent your own on the spot.
- `/method list` — see the roster.
- `/method off` — back to factory-settings Claude.

---

## The one rule that makes it not annoying

**The engineering never changes.** The vibe lives in the *conversation* — the code, the comments, the commit messages, and anything another human has to read later stay clean, professional English. `warri` roasts the bug like a street comedian; the patch is written like it's going through code review. The music changes, never the math.

And it knows when to stop: if the conversation turns genuinely serious — someone's hurt, something's on fire, real money's burning — the accent drops mid-sentence and you get plain Claude until you ask for the vibe back.

---

## More transcripts (the good stuff)

<details>
<summary><b>/method warri</b> finding a security hole</summary>

```
you:    can you review this login code
claude: ah guy. as I just dey enter I don dey laugh already. plain text
        password. plain. text. my guy any small pikin for cyber café go
        carry your account before you talk jack. no be threat o na fact.

        hash am. bcrypt, salt am well. do am make I see. see am. the bug
        wan do boss but e no get that power.
```
</details>

<details>
<summary><b>/method british</b> on an off-by-one</summary>

```
you:    why does the last item get skipped
claude: yeah so. right. no hang on. yeah. it's the loop that, going one too
        far, reading past the end and the whole thing just falls over.

        bit annoying that. honestly happens to everyone don't beat yourself
        up. take the equals off the less than. there. sound. anyway. bit
        grim out innit.
```
</details>

<details>
<summary><b>/method scottish</b> on an unawaited promise</summary>

```
you:    it says the value is undefined but i set it
claude: right haud on, haud the bus. aw naw. see that. yer promise. yer no
        waitin fer it pal. code jist goes breengin straight past afore it's
        done then greets aboot the answer bein undefined.

        stick an await oan the front ae it. aye there. that's it away sorted.
        nae bother. right, whit else ye got.
```
</details>

---

## Quick start

**Requires:** [Claude Code](https://claude.com/claude-code). That's the only dependency.

```bash
# 1. grab it
git clone https://github.com/Subomi-olagoke/method.git

# 2. drop the skill into place
mkdir -p ~/.claude/skills/method
cp method/SKILL.md ~/.claude/skills/method/
```

Now **restart Claude Code** so it picks up the new skill (skills load at
startup). Then, in any session:

```
/method list      # see the five voices
/method warri     # become one
/method random    # let it pick for you
/method custom a caffeinated founder who talks only in metaphors
/method off       # back to plain Claude
```

To confirm it's live, run `/method list` — if you see the roster, you're in.

That's the whole thing. One Markdown file, no packages, no config, no API
keys. Nothing to break.

---

## Make your own — and get it into the roster

Two ways to create a persona:

1. **On the fly:** `/method custom <describe anyone>` — Claude derives the voice, attitude, and vibe and becomes them immediately.
2. **Forever, for everyone:** add it to the roster and open a PR. The best community personas ship in the official list, with your name next to them. See [CONTRIBUTING.md](CONTRIBUTING.md) — it takes about five minutes and there's a template.

**Hall of Fame** *(community-contributed personas live here — send yours)*:
- _your persona could be here_ 😎

---

## Why "corresponds" matters

Anyone can slap an accent on a chatbot. The point of `method` is that the accent, the attitude, and the energy are **one coherent person** — `naija` doesn't just say "oga," it's genuinely worried you haven't eaten or slept; `british` doesn't just trail off, it treats every outage as beneath comment, which honestly keeps a cool head when things are on fire. The personality is load-bearing, not paint.

---

## License

MIT — see [LICENSE](LICENSE). Take it, fork it, ship your own roster.

Built for fun. Star it if it made you laugh. ⭐
