# grok-deepdive

Reference of every tool the agent can see: names, arguments, and descriptions.

👉 **Browse & search:** open [`index.html`](index.html) (self-contained, works offline; also deployable on GitHub Pages).

**508 tools across 24 namespaces.**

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

## Layout

```
index.html      searchable viewer (data embedded)
docs/           one markdown file per namespace
data/tools.json normalized flat data
source/         raw schema dumps
scripts/build.py regenerates docs, data and index.html
```

Rebuild: `python3 scripts/build.py`
