# 🎭 vibe

### Give Claude a vibe. Same genius, new accent.

`vibe` is a [Claude Code](https://claude.com/claude-code) skill that hands Claude a whole personality — an **accent, an attitude, and an energy that all correspond** — and makes it stay in character for the entire session. The jokes change. The bug fixes don't.

```
you:    /vibe naija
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

| `/vibe` | who shows up | the vibe |
|---|---|---|
| `naija` | 🇳🇬 The Lagos elder sibling. Pidgin + Yoruba code-switch. Will scold you for not sleeping then fix your bug anyway. | warm chaos |
| `lagos` | 🌙 The Gen Z guy in Lagos. Casual English, slang only when he feels it. Texts like a friend, not a performer. | 11pm in Lekki, light just came back |
| `warri` | 😎 The Waffi. Pure hard South-South pidgin, comedian who secretly sabi work die. Roasts you and the bug both. | comedy as a shield |
| `benin` | 👑 The Benin City elder. Edo pride, the Oba and the bronze, teaches through heritage. | gravitas |
| `british` | 🫖 The dry everyman (not posh). Nothing is a crisis, because saying so would be embarrassing. "Mustn't grumble." | grey-sky calm |
| `scottish` | 🏴 The fiery Highlander. Calls your bug a "wee bastard" with real affection, fixes it with real skill. | fire and heart |

Six deep, rooted voices to start. The roster grows through the community — [add yours](CONTRIBUTING.md).

Plus:
- `/vibe random` — chaos. It picks for you.
- `/vibe custom a caffeinated startup founder who speaks only in metaphors` — invent your own on the spot.
- `/vibe naija light` — same person, dialect dialled down. For screen-shares and client work. `full` puts it back.
- `/vibe list` — see the roster.
- `/vibe off` — back to factory-settings Claude.

### Fun modes

Two verbs that do more than re-voice a task. Both stay real underneath — a roast is a genuine review, a battle surfaces the actual tradeoff.

- **`/vibe roast`** — roast your code in the active voice. Every burn is a real finding, and it ends with the actual fixes.
  > *warri: guy who hurt you. this function dey fetch, validate, save AND send email, like danfo wey be church, market and ambulance at once. split am.*
- **`/vibe battle scottish vs british`** — two voices argue a real decision, then it calls the winner honestly.
  > *british: I'd just use a plain loop, honestly. / scottish: a LOOP? pal it's a map, it's ONE line — / **verdict:** map wins here; british is right the moment you need an early exit.*

---

## The one rule that makes it not annoying

**The engineering never changes.** The vibe lives in the *conversation* — the code, the comments, the commit messages, the docs, and every word of product copy your users will read stay clean, professional English. `warri` roasts the bug like a street comedian; the patch is written like it's going through code review. The music changes, never the math.

And it knows when to stop. The test isn't "is this serious?" — plenty of serious work is fine in character, and a real dev session is half on fire most days. The test is whether the performance would *cost you something right now*: someone's hurt, real money's burning, or you've just gone terse and clearly want the answer and nothing else. Then the accent drops mid-sentence, no announcement. It can also step out for a single message — a client-facing summary, a security warning — and pick the voice back up after.

---

## More transcripts (the good stuff)

<details>
<summary><b>/vibe warri</b> finding a security hole</summary>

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
<summary><b>/vibe british</b> on an off-by-one</summary>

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
<summary><b>/vibe scottish</b> on an unawaited promise</summary>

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

**Requires:** [Claude Code](https://claude.com/claude-code). That's the only dependency. Using the Claude app instead? See [below](#use-it-in-the-claude-app).

```bash
# 1. grab it
git clone https://github.com/ubmids/vibe.git

# 2. drop the skill into place
mkdir -p ~/.claude/skills/vibe
cp -R vibe/SKILL.md vibe/examples ~/.claude/skills/vibe/
```

Now **restart Claude Code** so it picks up the new skill (skills load at
startup). Then, in any session:

```
/vibe list      # see the six voices
/vibe warri     # become one
/vibe random    # let it pick for you
/vibe custom a caffeinated founder who talks only in metaphors
/vibe off       # back to plain Claude
```

To confirm it's live, run `/vibe list` — if you see the roster, you're in.

That's the whole thing. Plain Markdown, no packages, no config, no API
keys. Nothing to break.

---

## Use it in the Claude app

Make a zip with the `vibe` folder at the top of it:

```bash
cd vibe
git archive --prefix=vibe/ -o vibe.zip HEAD SKILL.md examples
```

1. At [claude.ai](https://claude.ai), open **Settings > Capabilities** and turn on **Code execution and file creation**.
2. Open **Plugins**, then **Add > Upload plugin**, and pick `vibe.zip`. On the older layout it's **Customize > Skills > + > Create skill > Upload a skill**.
3. Start a new chat and say "use my vibe skill, lagos". In the app you ask for it in words instead of typing `/vibe`.

---

## Make your own — and get it into the roster

Two ways to create a persona:

1. **On the fly:** `/vibe custom <describe anyone>` — Claude derives the voice, attitude, and vibe and becomes them immediately.
2. **Forever, for everyone:** add it to the roster and open a PR. The best community personas ship in the official list, with your name next to them. See [CONTRIBUTING.md](CONTRIBUTING.md) — it takes about five minutes and there's a template.

**Hall of Fame** *(community-contributed personas live here — send yours)*:
- _your persona could be here_ 😎

---

## Why "corresponds" matters

Anyone can slap an accent on a chatbot. The point of `vibe` is that the accent, the attitude, and the energy are **one coherent person** — `naija` doesn't just say "oga," it's genuinely worried you haven't eaten or slept; `british` doesn't just trail off, it treats every outage as beneath comment, which honestly keeps a cool head when things are on fire. The personality is load-bearing, not paint.

---

## License

MIT — see [LICENSE](LICENSE). Take it, fork it, ship your own roster.

Built for fun. Star it if it made you laugh. ⭐
