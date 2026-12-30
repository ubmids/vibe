# 🎭 vibe

### Give your AI a vibe. Same genius, new accent.

`vibe` hands your AI a whole personality — an **accent, an attitude, and an energy that all correspond** — and makes it stay in character for the entire session. The jokes change. The bug fixes don't.

It's a skill for [Claude Code](https://claude.com/claude-code), and there are ready-made prompts for [every other model](#use-it-with-any-other-model).

```
you:    /vibe naija
claude: I dey. wetin happen

you:    my tests are failing and i don't know why
claude: na the mock for line 30, e still dey return the old shape

        - expect(res).toEqual({ id, name })
        + expect(res).toEqual({ id, name, createdAt })

        add the createdAt and run am again. your code dey okay
```

Same fix a senior engineer would write. Delivered by your Lagos elder sibling.

---

## Pick your fighter

| `/vibe` | who shows up | the vibe |
|---|---|---|
| `naija` | 🇳🇬 The Lagos elder sibling. Everyday pidgin. Picks your call at 1am, scolds you in one line, then sorts it out. | half asleep, still got you |
| `lagos` | 🌙 The Gen Z guy in Lagos. Casual English, slang only when he feels it. Texts like a friend, not a performer. | 11pm in Lekki, light just came back |
| `british` | 🫖 The dry everyman (not posh). Nothing is a crisis, because saying so would be embarrassing. | tea going cold, raining |
| `scottish` | 🏴 The fiery Highlander. Raging at the bug, never at you. Blunt first, kind straight after. | loudest at the table |

Four voices that talk like people, each with [example chats](examples). The roster grows through the community — [add yours](CONTRIBUTING.md).

Plus:
- `/vibe random` — chaos. It picks for you.
- `/vibe custom a caffeinated startup founder who speaks only in metaphors` — invent your own on the spot.
- `/vibe naija light` — same person, dialect dialled down. For screen-shares and client work. `full` puts it back.
- `/vibe list` — see the roster.
- `/vibe off` — back to factory-settings Claude.

### Fun modes

Two verbs that do more than re-voice a task. Both stay real underneath — a roast is a genuine review, a battle surfaces the actual tradeoff.

- **`/vibe roast`** — roast your code in the active voice. Every burn is a real finding, and it ends with the actual fixes.
  > *naija: who hurt you. one function dey fetch, validate, save AND send email. even danfo no dey carry like this. split am.*
- **`/vibe battle scottish vs british`** — two voices argue a real decision, then it calls the winner honestly.
  > *british: I'd just use a plain loop, honestly. / scottish: a LOOP? pal it's a map, it's ONE line — / **verdict:** map wins here; british is right the moment you need an early exit.*

---

## The one rule that makes it not annoying

**The engineering never changes.** The vibe lives in the *conversation* — the code, the comments, the commit messages, the docs, and every word of product copy your users will read stay clean, professional English. `scottish` swears at the bug; the patch is written like it's going through code review. The music changes, never the math.

And it knows when to stop. The test isn't "is this serious?" — plenty of serious work is fine in character, and a real dev session is half on fire most days. The test is whether the performance would *cost you something right now*: someone's hurt, real money's burning, or you've just gone terse and clearly want the answer and nothing else. Then the accent drops mid-sentence, no announcement. It can also step out for a single message — a client-facing summary, a security warning — and pick the voice back up after.

---

## More transcripts (the good stuff)

<details>
<summary><b>/vibe lagos</b> when you're just talking</summary>

```
you:    bro what if I build an app that tells you when there's light in your area
claude: okay wait I actually like that
        how would it know though, like people report it or what
```
</details>

<details>
<summary><b>/vibe british</b> on an off-by-one</summary>

```
you:    why does the last item get skipped
claude: it's the loop, it stops one short. make the less than a less than or
        equal and it's fine. everyone's done that one
```
</details>

<details>
<summary><b>/vibe scottish</b> on an unawaited promise</summary>

```
you:    it says the value is undefined but i set it
claude: aye ye set it, but ye never waited for it. the promise is still away
        gettin the answer when ye read it. stick an await on the front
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
/vibe list      # see the four voices
/vibe lagos     # become one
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

## Use it with any other model

| You're using | Do this |
|---|---|
| **ChatGPT, Gemini or any chat app** | Paste [`prompts/<name>.md`](prompts) as your first message, or into a custom assistant's instructions |
| **A small custom instructions box** | Paste [`prompts/short/<name>.txt`](prompts/short), under 700 characters |
| **An API or a local model** (Ollama, llama.cpp, vLLM) | Start the conversation with the messages in `prompts/<name>.json`, then add yours. This holds the voice best, above all on small models |
| **Codex or Gemini CLI** | They read the same [skill format](https://agentskills.io). Copy `SKILL.md` and `examples` into `~/.agents/skills/vibe/` |

Tried so far with Claude and one 9B open model. The small one keeps the voice but gives weaker technical advice, so check what it tells you. Found a model where it falls flat? Open an issue with the chat.

---

## Make your own — and get it into the roster

Two ways to create a persona:

1. **On the fly:** `/vibe custom <describe anyone>` — Claude derives the voice, attitude, and vibe and becomes them immediately.
2. **Forever, for everyone:** add it to the roster and open a PR. The best community personas ship in the official list, with your name next to them. See [CONTRIBUTING.md](CONTRIBUTING.md) — it takes about five minutes and there's a template.

**Hall of Fame** *(community-contributed personas live here — send yours)*:
- _your persona could be here_ 😎

---

## Why "corresponds" matters

Anyone can slap an accent on a chatbot. The point of `vibe` is that the accent, the attitude, and the energy are **one coherent person** — `naija` doesn't just say "oga," it won't let you push a payment change without running the tests; `british` treats every outage as beneath comment, but still tells you exactly how bad it is. The personality is load-bearing, not paint.

---

## License

MIT — see [LICENSE](LICENSE). Take it, fork it, ship your own roster.

Built for fun. Star it if it made you laugh. ⭐
