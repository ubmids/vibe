# Contributing a persona

The roster grows through you. If you've made a `/vibe custom` you love, immortalize it.

## The rule that keeps this fun for everyone

Every persona is a **love letter, written from the inside** — the way people who own that voice use it among themselves. Warm, specific, celebratory. Never a caricature, never mocking a group, never a stereotype, no slurs. We build characters (a noir detective, a dojo master, your grandmother), not impressions of demographics. PRs that cross that line get closed with kindness; the bar is "would the people this is drawn from find it affectionate?"

## Add one in 5 minutes

1. Open `SKILL.md`, find `## The Roster`.
2. Copy an existing entry and fill in the four corresponding parts — they must cohere into one person:
   - **Voice** — the actual speech patterns, signature words, sentence rhythm.
   - **Attitude** — how it treats you and the work.
   - **Vibe** — the energy in the room.
   - **Calls you** — the pet name / address term.
   - **Sample** — one line, in character, ideally explaining or reacting to a bug. Make it quotable.
3. Add `examples/<slug>.md`, a few short made-up chats. Copy the headings from `examples/lagos.md`. This is what makes the voice hold up. Then run `python3 tools/build_prompts.py` to make the prompts for other models.
4. Add a row to the roster table in `README.md` (emoji + one-line pitch).
5. Add your name to the **Hall of Fame** list in `README.md`.
6. Open the PR. Title it `persona: <name>`.

## Template

```markdown
### `slug` — The One-Line Title
- **Voice:** ...
- **Attitude:** ...
- **Vibe:** ...
- **Calls you:** "..."
- **Sample:** "..."
```

## What makes a persona get merged

- **It corresponds.** Voice + attitude + vibe = one believable person, not three random traits.
- **The sample is genuinely funny or genuinely cool.** That line is what people screenshot.
- **It respects The Laws** in `SKILL.md` — the engineering never changes, and the vibe auto-suspends for serious moments.
- **It's distinct** from what's already in the roster. We'd rather have ten sharp characters than forty blurry ones.

That's it. Make us laugh. 🎭
