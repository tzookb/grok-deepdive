# `memory` (claude)

Persistent memory files.

**6 tools**

| Tool | Summary |
|---|---|
| [`memory_list`](#memory_list) | List memory files. |
| [`memory_read`](#memory_read) | Read one or more memory files. |
| [`memory_write`](#memory_write) | Create or overwrite a memory file. |
| [`memory_append`](#memory_append) | Add text to the end of a file. |
| [`memory_str_replace`](#memory_str_replace) | Replace one exact match in a file. |
| [`memory_delete`](#memory_delete) | Delete a memory document. |

## memory_list

List memory files.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path_prefix` | string |  |  |
| `include_preview` | boolean |  |  |
| `cursor` | string |  |  |

## memory_read

Read one or more memory files.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string \| string[] | ✅ | Up to 20 paths |

## memory_write

Create or overwrite a memory file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string | ✅ |  |
| `content` | string | ✅ |  |
| `if_version` | string | ✅ | Version token, or new |

## memory_append

Add text to the end of a file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string | ✅ |  |
| `content` | string | ✅ |  |
| `if_version` | string | ✅ |  |

## memory_str_replace

Replace one exact match in a file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string | ✅ |  |
| `old_str` | string | ✅ |  |
| `new_str` | string | ✅ |  |
| `if_version` | string | ✅ |  |

## memory_delete

Delete a memory document. You must pass if_version from a prior memory_read of the same path — this proves you've seen what you're deleting and catches concurrent changes. Use ONLY when the user explicitly asks to delete or forget an entire file or subject; for removing a single line, use memory_write with that line removed instead. Never delete proactively to clean up, deduplicate, or because a file looks stale.

Load first: `ToolSearch({ query: "select:mcp__memory__memory_delete" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `if_version` | string | ✅ | Concurrency token from the most recent memory_read of this path (shown as ``[version: <token>]`` in the read result). Required: deletes are irrecoverable, so you must read the file first and pass its current version to prove you've seen what you're removing. Never invent a value — use only a token returned by a prior tool call. |
| `path` | string | ✅ | Path of the memory document to delete (e.g. /topics/old-hobby.md). |
