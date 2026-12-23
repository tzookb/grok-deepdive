# `Claude_Docs` (claude)

Live docs that people and Claude edit together.

**8 tools**

| Tool | Summary |
|---|---|
| [`batch`](#batch) | Create a doc, or apply several operations to one doc atomically. |
| [`guide`](#guide) | Read the docs guides by topic. |
| [`update`](#update) | Edit a tab, rename a doc or tab, or change a stored value. |
| [`create`](#create) | Create one object in a doc: a tab, its contents, a comment, an upload record. |
| [`delete`](#delete) | Delete a tab, a comment, or a whole doc (restorable, unlike the app's Delete). |
| [`export`](#export) | Export one tab inline as base64: pdf, docx, html, text, markdown or notion (Notion-flavored markdown, what notion-create-pages takes). |
| [`query`](#query) | List a tab's or a doc's comment history (threads, replies, resolves). |
| [`read`](#read) | Read a doc (lists its tabs), a tab's contents, or a comment. |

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

Create one object in a doc: a tab, its contents, a comment, an upload record. A comment you start: ~25 words, even where earlier ones ran longer (more only if asked for detail), each source linked on the words that name it.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__create" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifact` | string |  |  |
| `container` | object |  |  |
| `container.id` | string | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.version` | string |  |  |
| `engine` | string |  |  |
| `object` | string (enum) | ✅ |  Values: `file`, `node`, `utterance`, `enum`, `blob`. |
| `opId` | string |  |  |
| `payload` | object \| string | ✅ |  |
| `verbose` | boolean |  |  |

## delete

Delete a tab, a comment, or a whole doc (restorable, unlike the app's Delete). A doc keeps at least one tab (deleting its last refuses `last_tab`): to start over, rewrite that tab's contents with `update`, never delete and recreate the tab. Delete a whole doc only when the user has asked to delete that doc.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__delete" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `container` | object |  |  |
| `container.id` | string | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.version` | string |  |  |
| `engine` | string |  |  |
| `opId` | string |  |  |
| `payload` | object \| string |  |  |
| `ref` | object | ✅ |  |
| `ref.id` | string | ✅ |  |
| `ref.object` | string (enum) | ✅ |  Values: `project`, `file`, `node`, `utterance`. |
| `verbose` | boolean |  |  |

## export

Export one tab inline as base64: pdf, docx, html, text, markdown or notion (Notion-flavored markdown, what notion-create-pages takes). To just keep the file in the doc's files, create a blob {from: {object: "file", id}, format} instead (no large result). Not for a Sheet (engine workbook): see guide topic.sheets.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__export" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `container` | object | ✅ |  |
| `container.id` | string | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.version` | string |  |  |
| `file` | string |  | A tab's id: files[].id when you read the doc, so read it first if you have none. Send file or scope "all", never both or neither. This tool cannot export slides, web pages or local files. |
| `format` | string (enum) | ✅ |  Values: `markdown`, `text`, `html`, `docx`, `pdf`, `notion`. |
| `maxBytes` | integer |  | For pdf or docx, send only a limit the user gave: a larger file loses pictures, is split or isn't sent. 1 = no file, just its size and a pdf's page count. Markdown, text, html are cut to a small limit. _(minimum=1, maximum=11534336)_ |
| `paper` | string (enum) |  |  Values: `letter`, `a4`. |
| `pictures` | string (enum) |  | "fit": send it only when a refusal offers it or a docx's notes say `(file too large to deliver)`, and only where you have a shell or file tools (your client then saves the large result as a file). The file may keep the pictures that fit. `data.notes` counts those left out: tell the user how many. Those counts come first, in the result's first 2,000 characters. Values: `fit`. |
| `scope` | string (enum) |  | Never send before reading the doc. If it has several tabs, none private or a draft, and the user asked for the doc, send "all" in place of file to join them. Values: `all`, `tab`. |

## query

List a tab's or a doc's comment history (threads, replies, resolves).

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__query" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `container` | object |  |  |
| `container.id` | string | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.version` | string |  |  |
| `object` | string (enum) |  |  Values: `utterance`. |
| `payload` | object \| string |  |  |

## read

Read a doc (lists its tabs), a tab's contents, or a comment. A claude.ai/[code/]artifact/[<title>-]<id> link → `ref {"object":"project","id":"<id>"}` first; reads inside it take `container {"kind":"project","id":"<id>"}`.

Load first: `ToolSearch({ query: "select:mcp__Claude_Docs__read" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `container` | object |  |  |
| `container.id` | string | ✅ |  |
| `container.kind` | string | ✅ |  |
| `container.version` | string |  |  |
| `engine` | string |  |  |
| `payload` | object \| string |  |  |
| `ref` | object | ✅ |  |
| `ref.id` | string | ✅ |  |
| `ref.object` | string (enum) | ✅ |  Values: `project`, `file`, `node`, `utterance`, `enum`, `blob`. |
