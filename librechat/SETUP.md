# Charter Builder on LibreChat

One agent, set up once, works on any LibreChat deployment, AlmmaGPT included. Nothing needs to change in LibreChat.

## Create the agent

In the Agent Builder:

| Field | Value |
| --- | --- |
| Name | Charter Builder |
| Description | Writes the Delegation Charter for one of your agents: who answers for it, what it must never do, and when it stops. |
| Instructions | Paste the whole of [INSTRUCTIONS.md](../INSTRUCTIONS.md). |
| Model | Any model your deployment trusts with long instructions. |
| Conversation starters | "I have a draft charter from the diagnostic" · "Help me write a charter for my agent" · "Review this charter" |
| Tools | None needed. When a charter registry's MCP server is connected (see below), add its `validate_charter` and `create_charter` tools. |

If your deployment offers artifacts, turn them on for this agent, so the readable charter opens beside the chat.

Share it with the people who own agents. It reads only what they paste into the chat.

## With the diagnostic

An admin runs [librechat-charter-diagnostic](https://github.com/almma-ai/librechat-charter-diagnostic), which writes a draft charter for every agent, with a fingerprint of the agent's stored configuration. Each owner pastes their agent's draft into a chat with the Charter Builder. The builder asks only what the diagnostic could not infer, keeps the fingerprint unchanged, and returns the readable charter and the finished JSON.

## With a charter registry

The builder checks and saves charters through a registry's MCP tools when they are connected, and only when the owner asks. Any registry that follows the specification can be used. Almma's hosted registry at charters.almma.ai is being built and is not live yet; until it is, owners keep the JSON where their organization keeps policy, and products can register publicly at [almma-ai/charter-registry](https://github.com/almma-ai/charter-registry).
