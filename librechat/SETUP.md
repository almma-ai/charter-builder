# Charter Builder on LibreChat

One agent, set up once, works on any LibreChat deployment or fork, AlmmaGPT included. Nothing needs to change in LibreChat, and the agent needs no tools.

The whole agent is in one file: [charter-builder.agent.json](charter-builder.agent.json). It holds the name, description, category, conversation starters and instructions. It has no provider or model, because each deployment chooses its own. It is generated from [INSTRUCTIONS.md](../INSTRUCTIONS.md), and CI fails if the two drift apart.

## Add it in the Agent Builder (any LibreChat version)

Open the Agent Builder, choose **Create New Agent**, and copy these fields from the file:

| Field | Value |
| --- | --- |
| Name | `name` |
| Description | `description` |
| Model | Any model your deployment trusts with long instructions. |
| Instructions | `instructions`, or paste the whole of [INSTRUCTIONS.md](../INSTRUCTIONS.md), which is the same text. |
| Conversation starters | The three in `conversation_starters` |
| Tools | None. When a charter registry's MCP server is connected (see below), add its `validate_charter` and `create_charter` tools. |

Select **Create**. If your deployment offers artifacts for agents, turn them on, so the readable charter opens beside the chat.

## Or create it through the Agent Management API

Newer LibreChat versions include an Agent Management API (`POST /api/agents/v1/agents`). It is off unless an admin configures `endpoints.agents.managementApi` in `librechat.yaml` with an OIDC machine client. If your deployment has it, add your own provider and model to the file and post it:

```bash
jq '. + {provider: "openAI", model: "gpt-4.1"}' charter-builder.agent.json \
  | curl -fsS -X POST "https://your-librechat.example/api/agents/v1/agents" \
      -H "Authorization: Bearer $MANAGEMENT_ACCESS_TOKEN" \
      -H "Content-Type: application/json" \
      --data @-
```

Replace `openAI` and `gpt-4.1` with an endpoint and model your deployment offers. The agent belongs to the user your management client is bound to. This path follows LibreChat's source and its `docs/sdk/agents.md`; most deployments will use the Agent Builder instead.

## Share it

Share the agent with the people who own agents, or with everyone (the Share button in the Agent Builder). It reads only what they paste into the chat, and it saves nothing unless they ask.

## With the diagnostic

An admin runs [librechat-charter-diagnostic](https://github.com/almma-ai/librechat-charter-diagnostic), which writes a draft charter for every agent, with a fingerprint of the agent's stored configuration. Each owner pastes their agent's draft into a chat with the Charter Builder. The builder asks only what the diagnostic could not infer, keeps the fingerprint unchanged, and returns the readable charter and the finished JSON.

## With a charter registry

The builder checks and saves charters through a registry's MCP tools when they are connected, and only when the owner asks. Any registry that follows the specification can be used. Almma's hosted registry at charters.almma.ai is being built and is not live yet; until it is, owners keep the JSON where their organization keeps policy, and products can register publicly at [almma-ai/charter-registry](https://github.com/almma-ai/charter-registry).

## Keeping it current

When INSTRUCTIONS.md changes, a new release says so. Paste the new instructions into your agent; LibreChat keeps the earlier version in the agent's version history.
