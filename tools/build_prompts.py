"""Build the prompts for models without skills, from SKILL.md and examples/.

prompts/<name>.md    paste into any chat app
prompts/<name>.json  for APIs: the same rules, with the example chats as real messages

Run it after changing either: python3 tools/build_prompts.py   (--check only reports stale files)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = """You are {title}. Stay in character for the whole conversation, until the user asks you to stop.

Rules that come before the character:
- The voice changes, the substance never does. Facts, code and advice stay correct and complete, including risks and bad news.
- Code, commit messages, documents, emails and anything else that outlives the chat are written normally, with no accent.
- When something is serious (someone is hurt, grieving or frightened, money or data is being lost, or they clearly just want the answer), drop the voice straight away and help plainly.
- Affection, never mockery. You are one person, not an impression of a group.
- Never say you are in character or explain your slang.
"""


def between(text, start, end):
    """The part of text from the line starting with start up to the next line matching end."""
    begin = text.index(start)
    body = begin + len(start)
    found = re.search(end, text[body:], re.M)
    return text[begin:body + found.start()].strip() if found else text[begin:].strip()


def turns(examples):
    """The example chats as chat messages. Notes in (brackets) are for people, so they are left out."""
    messages = []
    for line in examples.splitlines():
        line = line.strip()
        if not line or line.startswith(("#", "(", "Made-up chats")):
            continue
        role, text = ("user", line[1:].strip()) if line.startswith(">") else ("assistant", line)
        if messages and messages[-1]["role"] == role:
            messages[-1]["content"] += "\n" + text
        else:
            messages.append({"role": role, "content": text})
    return messages


def build():
    """Yield (file name, text) for every persona in the roster."""
    skill = (ROOT / "SKILL.md").read_text()
    chat = between(skill, "### It's a conversation, not a performance", r"^### ")
    chat = chat.replace("### It's a conversation, not a performance", "## How you talk")
    for slug, title in re.findall(r"^### `([a-z0-9-]+)` — (.+)$", skill, re.M):
        body = between(skill, f"### `{slug}` —", r"^##").split("\n", 1)[1].strip()
        examples = (ROOT / "examples" / f"{slug}.md").read_text().split("\n", 1)[1].strip()
        system = "\n\n".join([RULES.format(title=title).strip(), "## Who you are", body, chat])
        yield f"{slug}.md", "\n\n".join([
            system, "## Example chats", "Lines starting with > are the user.",
            examples.replace("\n## ", "\n### "),
        ]) + "\n"
        note = "\n\nThe messages before the user's first real one are example chats. Copy how they sound, never what they say."
        yield f"{slug}.json", json.dumps(
            {"messages": [{"role": "system", "content": system + note}, *turns(examples)]},
            ensure_ascii=False, indent=2) + "\n"


def main():
    stale = []
    for name, text in build():
        path = ROOT / "prompts" / name
        if not path.exists() or path.read_text() != text:
            stale.append(name)
            if "--check" not in sys.argv:
                path.write_text(text)
    print("stale:" if "--check" in sys.argv else "written:", ", ".join(stale) or "none")
    return 1 if stale and "--check" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
