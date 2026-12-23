# `Claude_Docs` (claude)

Live docs that people and Claude edit together.

**8 tools**

| Tool | Summary |
|---|---|
| [`batch`](#batch) | Create a doc, or apply several operations to one doc atomically. |
| [`guide`](#guide) | Read the docs guides by topic. |
| [`update`](#update) | Edit a tab, rename a doc or tab, or change a stored value. |
| [`create`](#create) | Create one object in a doc: a tab, its contents, a comment or an upload record. |
| [`delete`](#delete) | Delete a tab, a comment or a whole doc. |
| [`export`](#export) | Export a tab inline as base64. |
| [`query`](#query) | List the comment history of a tab or doc: threads, replies and resolves. |
| [`read`](#read) | Read a doc and its tab list, one tab's contents, or a comment. |

## batch

Create a doc, or apply several operations to one doc atomically.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `batch` | any[] |  |  |
| `container` | object |  |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string |  |  |
| `container.create` | object |  |  |
| `opId` | string |  |  |
| `verbose` | boolean |  |  |

## guide

Read the docs guides by topic.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `items` | any[] |  |  |

## update

Edit a tab, rename a doc or tab, or change a stored value.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ref` | object | ✅ |  |
| `ref.object` | string (enum) | ✅ |  Values: `project`, `file`, `node`, `utterance`, `enum`. |
| `ref.id` | string | ✅ |  |
| `payload` | object \| string | ✅ |  |
| `container` | object |  |  |
| `answering` | string |  |  |
| `engine` | string |  |  |
| `opId` | string |  |  |
| `verbose` | boolean |  |  |

## create

Create one object in a doc: a tab, its contents, a comment or an upload record.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__create" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `object` | string (enum) | ✅ |  Values: `file`, `node`, `utterance`, `enum`, `blob`. |
| `payload` | object \| string | ✅ |  |
| `container` | object |  |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.version` | string |  |  |
| `artifact` | string |  |  |
| `engine` | string |  |  |
| `opId` | string |  |  |
| `verbose` | boolean |  |  |

## delete

Delete a tab, a comment or a whole doc. Restorable. A doc always keeps at least one tab.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__delete" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ref` | object | ✅ |  |
| `ref.object` | string (enum) | ✅ |  Values: `project`, `file`, `node`, `utterance`. |
| `ref.id` | string | ✅ |  |
| `container` | object |  |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.version` | string |  |  |
| `payload` | object \| string |  |  |
| `engine` | string |  |  |
| `opId` | string |  |  |
| `verbose` | boolean |  |  |

## export

Export a tab inline as base64.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__export" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `container` | object | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.version` | string |  |  |
| `format` | string (enum) | ✅ |  Values: `markdown`, `text`, `html`, `docx`, `pdf`, `notion`. |
| `file` | string |  | Tab id. Send this or scope all, never both |
| `scope` | string (enum) |  |  Values: `all`, `tab`. |
| `paper` | string (enum) |  |  Values: `letter`, `a4`. |
| `maxBytes` | integer |  | 1-11534336. A value of 1 returns only the size |
| `pictures` | string (enum) |  | Only after a refusal offers it Values: `fit`. |

## query

List the comment history of a tab or doc: threads, replies and resolves.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__query" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `object` | string (enum) |  |  Values: `utterance`. |
| `payload` | object \| string |  |  |
| `container` | object |  |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.version` | string |  |  |

## read

Read a doc and its tab list, one tab's contents, or a comment.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__read" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ref` | object | ✅ |  |
| `ref.object` | string (enum) | ✅ |  Values: `project`, `file`, `node`, `utterance`, `enum`, `blob`. |
| `ref.id` | string | ✅ |  |
| `container` | object |  |  |
| `container.kind` | string | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.version` | string |  |  |
| `payload` | object \| string |  |  |
| `engine` | string |  |  |
