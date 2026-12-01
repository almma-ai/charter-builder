"""Build the skill and the LibreChat agent file from INSTRUCTIONS.md, or check they are in sync.

Usage: python scripts/build_skill.py [--check]

INSTRUCTIONS.md is the one source. It becomes:
  skills/delegation-charter/SKILL.md         the same text, with skill frontmatter
  librechat/charter-builder.agent.json       a LibreChat agent definition, without
                                             provider and model (each deployment
                                             chooses its own)
Nothing here touches the network.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONT = """---
name: delegation-charter
description: Help the owner of an AI agent write its Delegation Charter (spec v0.1.3): who answers for it, what it must never do, when it stops and hands off, and its limits. Produces a readable charter and the JSON form. Use when someone asks to write, draft, review or register a charter, a never-do list or escalation rules for an agent.
---

"""


AGENT = {
    "name": "Charter Builder",
    "description": "Writes the Delegation Charter for one of your agents: who answers for it, what it must never do, and when it stops.",
    "category": "general",
    "conversation_starters": [
        "I have a draft charter from the diagnostic",
        "Help me write a charter for my agent",
        "Review this charter",
    ],
    "tools": [],
}


def instructions() -> str:
    return (ROOT / "INSTRUCTIONS.md").read_text(encoding="utf-8")


def build_skill() -> str:
    return FRONT + instructions()


def build_agent() -> str:
    agent = dict(AGENT)
    agent["instructions"] = instructions()
    return json.dumps(agent, ensure_ascii=False, indent=2) + "\n"


OUTPUTS = {
    ROOT / "skills" / "delegation-charter" / "SKILL.md": build_skill,
    ROOT / "librechat" / "charter-builder.agent.json": build_agent,
}

if __name__ == "__main__":
    if "--check" in sys.argv:
        stale = [p for p, f in OUTPUTS.items() if not p.exists() or p.read_text(encoding="utf-8") != f()]
        for p in stale:
            print(f"{p.relative_to(ROOT)} is out of sync: run python scripts/build_skill.py")
        if not stale:
            print("in sync")
        sys.exit(1 if stale else 0)
    for p, f in OUTPUTS.items():
        p.write_text(f(), encoding="utf-8")
        print(f"wrote {p.relative_to(ROOT)}")
