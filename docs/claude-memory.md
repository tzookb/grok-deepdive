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
| [`memory_delete`](#memory_delete) | Delete a whole memory file. |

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

Delete a whole memory file. Only when the user asks to forget it.

Load first: `ToolSearch({ query: "select:mcp__memory__memory_delete" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string | ✅ |  |
| `if_version` | string | ✅ | Version token from the latest read |
