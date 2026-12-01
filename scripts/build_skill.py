"""Build skills/delegation-charter/SKILL.md from INSTRUCTIONS.md, or check it is in sync.

Usage: python scripts/build_skill.py [--check]

INSTRUCTIONS.md is the one source: the LibreChat agent pastes it as its
instructions, and the skill wraps the same text with the frontmatter that
skill-based assistants read. Nothing here touches the network.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONT = """---
name: delegation-charter
description: Help the owner of an AI agent write its Delegation Charter (spec v0.1.3): who answers for it, what it must never do, when it stops and hands off, and its limits. Produces a readable charter and the JSON form. Use when someone asks to write, draft, review or register a charter, a never-do list or escalation rules for an agent.
---

"""


def build() -> str:
    return FRONT + (ROOT / "INSTRUCTIONS.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    target = ROOT / "skills" / "delegation-charter" / "SKILL.md"
    if "--check" in sys.argv:
        ok = target.exists() and target.read_text(encoding="utf-8") == build()
        print("in sync" if ok else "SKILL.md is out of sync: run python scripts/build_skill.py")
        sys.exit(0 if ok else 1)
    target.write_text(build(), encoding="utf-8")
    print(f"wrote {target.relative_to(ROOT)}")
