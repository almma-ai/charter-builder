# Charter Builder

An assistant that helps the owner of an AI agent write its [Delegation Charter](https://github.com/almma-ai/delegation-charter): who answers for the agent, what it must never do, when it must stop and hand the work to a person, and its limits. It produces a charter anyone can read in a minute, and the same charter as JSON that any tool or registry can check.

Software can propose most of a charter. Only a person can decide who answers for the agent, who approves it, and what it must never do. The builder asks exactly those questions, one at a time.

## Use it

| Where | How |
| --- | --- |
| LibreChat, including AlmmaGPT and any LibreChat deployment or fork | Create one agent from [librechat/charter-builder.agent.json](librechat/charter-builder.agent.json), in the Agent Builder or through the Agent Management API: [librechat/SETUP.md](librechat/SETUP.md) |
| Assistants that load skills | [skills/delegation-charter/SKILL.md](skills/delegation-charter/SKILL.md) |
| Anywhere else | Paste [INSTRUCTIONS.md](INSTRUCTIONS.md) as a custom assistant's instructions |

It starts from whatever the owner has: a draft from [librechat-charter-diagnostic](https://github.com/almma-ai/librechat-charter-diagnostic), the agent's settings pasted in, or nothing. See [the readable charter for the specification's example agent](examples/estimate-intake.md).

## What it never does

- Activates or approves a charter on its own.
- Invents names, tools or dates.
- Writes or changes an agent fingerprint. Fingerprints come only from the platform's stored configuration.
- Asks for passwords, keys, payment details, health information or government IDs.
- Saves or registers anything unless the owner asks.

## Neutral by design

The builder follows the open specification and works with any registry that implements it, not only Almma's. INSTRUCTIONS.md is the single source of the text: `python scripts/build_skill.py` regenerates the skill and the LibreChat agent file from it, and CI fails if they drift apart.

## License

Apache-2.0. The Delegation Charter Specification itself is CC BY 4.0.
