# `memory` (claude)

Persistent memory files.

**6 tools**

| Tool | Summary |
|---|---|
| [`memory_list`](#memory_list) | List memory documents (optionally under a path prefix), sorted by path. |
| [`memory_read`](#memory_read) | Read one or more memory documents. |
| [`memory_write`](#memory_write) | Create or update a memory document with full content. |
| [`memory_append`](#memory_append) | Add text to the end of a memory document without resending its content. |
| [`memory_str_replace`](#memory_str_replace) | Edit a memory document by replacing one exact text match. |
| [`memory_delete`](#memory_delete) | Delete a memory document. |

## memory_list

List memory documents (optionally under a path prefix), sorted by path. Returns path, size, and last-updated time for each. Results are capped; use cursor to page through large stores, or narrow with path_prefix. Set include_preview=true to also get a one-line content preview per file. Use memory_read for full content.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `cursor` | string |  | Path of the last entry from a previous call. Returns entries after this path. Use with the same path_prefix to page through a large directory. |
| `include_preview` | boolean |  | If true, include a one-line preview of each file's content (the frontmatter ``description:`` value, or first non-empty body line if absent). Slower — requires reading every file. Use when deciding which files to memory_read. |
| `path_prefix` | string |  | Optional path prefix to filter results (e.g. /topics/ lists only docs under /topics/). Matching is directory-aligned: a bare prefix is treated as a directory (/topics and /topics/ are equivalent), and a file path matches nothing — use memory_read for a single file. Results are capped — narrow with a prefix or page with cursor for large stores. |

## memory_read

Read one or more memory documents. Returns each document's content and last-updated time. Pass a list of paths to read several files in a single call instead of one call per file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string \| string[] | ✅ | Path of the memory document to read (e.g. /topics/schedule.md), or a list of up to 20 paths to read together in one call. |

## memory_write

Create or update a memory document with full content. Overwrites if the path already exists: content replaces the ENTIRE document — this is not an append or a patch. Include every existing line you intend to keep; any line you omit is deleted. Use this to save durable patterns you learn about the user — not today's specific events. Always pass if_version: the version token from your most recent memory_read or memory_write of this path, or the literal word new (without quotes) for a file that does not yet exist. The listing shows paths but not version tokens, so for any file already there you must memory_read it first. Writes with if_version=new to an existing path are rejected so you can't overwrite content you haven't seen. Both the rejection and a version conflict return the current content so you can merge and retry (for a file past 9,000 characters, its version and an instruction to read it again instead). The result includes the new version token for follow-up writes. PRIVACY: never file, for anyone, even if asked: government-ID, payment-card or financial-account numbers; immigration status; caste; a minor user's own age or date of birth; sexual history or activity; sexual, physical or other abuse; criminal history, violence or crime-victim status; suicide, self-harm or disordered eating; conduct violating Anthropic's usage policy; health or personality inferences the user did not state. Outside that list, stated health, sexual orientation, gender identity, race, ethnicity, religion, political beliefs, union membership, disability and finances follow your system prompt's privacy rules: write them as stated, in a separate write, only where those rules say a save-time consent check decides; otherwise leave them out. Omissions get no placeholder or reworded form.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string | ✅ | Full text content to write (UTF-8). Replaces the entire document — any line you omit is deleted. Empty or whitespace-only content is rejected. Size-capped; oversized writes are rejected with the byte limit in the error. |
| `if_version` | string | ✅ | Pass the 12-character version token from your most recent memory_read or memory_write of this file. For a file that does not yet exist (not shown in the listing), pass the literal word new (without quotes). For any file already in the listing, memory_read it first to get its version token — the listing itself does not contain version tokens. Never invent a value. |
| `path` | string | ✅ | Path of the document to create or update (e.g. /topics/schedule.md). |

## memory_append

Add text to the end of a memory document without resending its content. The appended text is placed on a new line after the existing content. Cheaper than memory_write for adding a fact to an existing file — you send only the addition. Always pass if_version: the version token from your most recent memory_read or memory_write of this path, or the literal word new (without quotes) to create the file. Appends with if_version=new to an existing path are rejected and return the current content so you can retry with its version (for a file past 9,000 characters, its version and an instruction to read it again instead). Do not append a fact the file already states — update it with memory_str_replace instead; files are size-capped, so prefer editing and condensing over repeated appends. The result includes the new version token. PRIVACY: never file, for anyone, even if asked: government-ID, payment-card or financial-account numbers; immigration status; caste; a minor user's own age or date of birth; sexual history or activity; sexual, physical or other abuse; criminal history, violence or crime-victim status; suicide, self-harm or disordered eating; conduct violating Anthropic's usage policy; health or personality inferences the user did not state. Outside that list, stated health, sexual orientation, gender identity, race, ethnicity, religion, political beliefs, union membership, disability and finances follow your system prompt's privacy rules: write them as stated, in a separate write, only where those rules say a save-time consent check decides; otherwise leave them out. Omissions get no placeholder or reworded form.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string | ✅ | Text to add at the end of the file (UTF-8). A newline separates it from the existing content. The merged file is size-capped; oversized results are rejected with the byte limit in the error. _(minLength=1)_ |
| `if_version` | string | ✅ | Pass the 12-character version token from your most recent memory_read or memory_write of this file, or the literal word new (without quotes) for a file that does not yet exist. Never invent a value. |
| `path` | string | ✅ | Path of the memory document to append to (e.g. /topics/schedule.md). |

## memory_str_replace

Edit a memory document by replacing one exact text match. old_str must match the file content in exactly one place, including whitespace and newlines — zero or multiple matches are rejected (widen old_str with surrounding text until it is unique). new_str replaces it; pass an empty new_str to delete the matched text. Cheaper than memory_write for small edits — you send only the text that changes, not the whole file. Always pass if_version: the version token from your most recent memory_read or memory_write of this path; edits require one, so memory_read the file first if you do not have it. A version conflict or a failed match returns the current content so you can retry in one turn (for a file past 9,000 characters, its version and an instruction to read it again instead). The result includes the new version token for follow-up edits. PRIVACY: never file, for anyone, even if asked: government-ID, payment-card or financial-account numbers; immigration status; caste; a minor user's own age or date of birth; sexual history or activity; sexual, physical or other abuse; criminal history, violence or crime-victim status; suicide, self-harm or disordered eating; conduct violating Anthropic's usage policy; health or personality inferences the user did not state. Outside that list, stated health, sexual orientation, gender identity, race, ethnicity, religion, political beliefs, union membership, disability and finances follow your system prompt's privacy rules: write them as stated, in a separate write, only where those rules say a save-time consent check decides; otherwise leave them out. Omissions get no placeholder or reworded form.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `if_version` | string | ✅ | Pass the 12-character version token from your most recent memory_read or memory_write of this file. Required — if you do not have one, memory_read the file first. Never invent a value. |
| `new_str` | string | ✅ | Replacement text. Pass an empty string to delete the matched text. |
| `old_str` | string | ✅ | Exact text to replace. Must match the file content in exactly one place, including whitespace and newlines — the edit is rejected on zero or multiple matches. Make it unique by including surrounding text. _(minLength=1)_ |
| `path` | string | ✅ | Path of the memory document to edit (e.g. /topics/schedule.md). |

## memory_delete

Delete a memory document. You must pass if_version from a prior memory_read of the same path — this proves you've seen what you're deleting and catches concurrent changes. Use ONLY when the user explicitly asks to delete or forget an entire file or subject; for removing a single line, use memory_write with that line removed instead. Never delete proactively to clean up, deduplicate, or because a file looks stale.

Load first: `ToolSearch({ query: "select:mcp__memory__memory_delete" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `if_version` | string | ✅ | Concurrency token from the most recent memory_read of this path (shown as ``[version: <token>]`` in the read result). Required: deletes are irrecoverable, so you must read the file first and pass its current version to prove you've seen what you're removing. Never invent a value — use only a token returned by a prior tool call. |
| `path` | string | ✅ | Path of the memory document to delete (e.g. /topics/old-hobby.md). |
