# grok-deepdive

Reference of every tool the agent can see: names, arguments, and descriptions. Covers Grok Bot and Claude.

👉 **Browse & search:** open [`index.html`](index.html) (self-contained, works offline; also deployable on GitHub Pages).

**Grok Bot: 508 tools across 24 namespaces.**

**Claude: 204 tools and 27 skills across 11 namespaces.**

# Grok Bot

## Core (direct) tools

| Namespace | Tools | Doc |
|---|--:|---|
| `core` | 17 | [docs/direct-core.md](docs/direct-core.md) |

## Cursor namespaces

| Namespace | Tools | Doc |
|---|--:|---|
| `cursor.agents` | 3 | [docs/cursor-cursor.agents.md](docs/cursor-cursor.agents.md) |
| `cursor.bot` | 15 | [docs/cursor-cursor.bot.md](docs/cursor-cursor.bot.md) |
| `cursor.box` | 9 | [docs/cursor-cursor.box.md](docs/cursor-cursor.box.md) |
| `cursor.concierge` | 14 | [docs/cursor-cursor.concierge.md](docs/cursor-cursor.concierge.md) |
| `cursor.connectors` | 17 | [docs/cursor-cursor.connectors.md](docs/cursor-cursor.connectors.md) |
| `cursor.device` | 11 | [docs/cursor-cursor.device.md](docs/cursor-cursor.device.md) |
| `cursor.keychain` | 11 | [docs/cursor-cursor.keychain.md](docs/cursor-cursor.keychain.md) |
| `cursor.meetings` | 5 | [docs/cursor-cursor.meetings.md](docs/cursor-cursor.meetings.md) |
| `cursor.messaging` | 6 | [docs/cursor-cursor.messaging.md](docs/cursor-cursor.messaging.md) |
| `cursor.studio` | 9 | [docs/cursor-cursor.studio.md](docs/cursor-cursor.studio.md) |
| `cursor.support` | 2 | [docs/cursor-cursor.support.md](docs/cursor-cursor.support.md) |
| `cursor.team` | 13 | [docs/cursor-cursor.team.md](docs/cursor-cursor.team.md) |
| `cursor.web` | 4 | [docs/cursor-cursor.web.md](docs/cursor-cursor.web.md) |

## MCP servers

| Namespace | Tools | Doc |
|---|--:|---|
| `cursor-github` | 75 | [docs/mcp-cursor-github.md](docs/mcp-cursor-github.md) |
| `cursor-origin` | 34 | [docs/mcp-cursor-origin.md](docs/mcp-cursor-origin.md) |
| `user-Gmail` | 25 | [docs/mcp-user-Gmail.md](docs/mcp-user-Gmail.md) |
| `user-Google-calendar` | 15 | [docs/mcp-user-Google-calendar.md](docs/mcp-user-Google-calendar.md) |
| `user-Google-drive` | 102 | [docs/mcp-user-Google-drive.md](docs/mcp-user-Google-drive.md) |
| `user-X-money` | 3 | [docs/mcp-user-X-money.md](docs/mcp-user-X-money.md) |
| `user-X` | 90 | [docs/mcp-user-X.md](docs/mcp-user-X.md) |
| `user-juice` | 13 | [docs/mcp-user-juice.md](docs/mcp-user-juice.md) |
| `x-drafts` | 2 | [docs/mcp-x-drafts.md](docs/mcp-x-drafts.md) |
| `x` | 13 | [docs/mcp-x.md](docs/mcp-x.md) |

# Claude

Deferred tools appear to Claude by name only until `ToolSearch` loads their schema. Their full descriptions and schemas, as `ToolSearch` returned them, are in `source/claude`. Tools that are always in context have the same argument names and types, with condensed descriptions. Third-party connectors are left out.

| Namespace | Tools | Deferred | Doc |
|---|--:|--:|---|
| `core` | 44 | 19 | [docs/claude-core.md](docs/claude-core.md) |
| `claude_ai` | 15 | 1 | [docs/claude-claude_ai.md](docs/claude-claude_ai.md) |
| `Claude_Docs` | 8 | 5 | [docs/claude-Claude_Docs.md](docs/claude-Claude_Docs.md) |
| `claude-artifacts` | 58 | 49 | [docs/claude-claude-artifacts.md](docs/claude-claude-artifacts.md) |
| `claude-code-remote` | 14 | 8 | [docs/claude-claude-code-remote.md](docs/claude-claude-code-remote.md) |
| `claude-in-chrome` | 20 | 20 | [docs/claude-claude-in-chrome.md](docs/claude-claude-in-chrome.md) |
| `memory` | 6 | 1 | [docs/claude-memory.md](docs/claude-memory.md) |
| `remote-browser` | 22 | 1 | [docs/claude-remote-browser.md](docs/claude-remote-browser.md) |
| `visualize` | 2 | 0 | [docs/claude-visualize.md](docs/claude-visualize.md) |
| `widgets` | 15 | 0 | [docs/claude-widgets.md](docs/claude-widgets.md) |
| `skills` | 27 |  | [docs/claude-skills.md](docs/claude-skills.md) |

## Layout

```
index.html      searchable viewer (data embedded)
docs/           one markdown file per namespace
data/tools.json normalized flat data (Grok Bot)
data/claude.json normalized flat data (Claude)
source/         raw schema dumps
scripts/build.py regenerates docs, data and index.html
```

Rebuild: `python3 scripts/build.py`
