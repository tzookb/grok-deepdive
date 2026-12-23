# `claude-artifacts` (claude)

Hosted pages: publishing, types, databases, files, comments and profile.

**58 tools**

| Tool | Summary |
|---|---|
| [`copy_library_asset`](#copy_library_asset) | Copy a library item into an artifact. |
| [`edit_version`](#edit_version) | Publish a new version by exact text replacement. |
| [`get_artifact`](#get_artifact) | Read an artifact's current state without its content. |
| [`get_listing_status`](#get_listing_status) | Check whether artifacts are on the public profile. |
| [`guide`](#guide) | Rules for writing and publishing pages. |
| [`list_artifacts`](#list_artifacts) | List artifacts the user can open. |
| [`publish_files`](#publish_files) | Publish an artifact from files on disk. |
| [`publish_version`](#publish_version) | Publish an artifact from inline HTML. |
| [`read_artifact`](#read_artifact) | Read an artifact's HTML. |
| [`change_details`](#change_details) | Change the name or description of artifacts without republishing. |
| [`change_listing`](#change_listing) | Add artifacts to the public profile, remove them, or set auto-update. |
| [`copy_asset`](#copy_asset) | Copy assets from one artifact into another. |
| [`copy_file`](#copy_file) | Copy published files from another artifact as one new version. |
| [`create_folder`](#create_folder) | Make a private folder on the user's Artifacts page. |
| [`create_from_type`](#create_from_type) | Create an artifact from a type such as Slides, Design or Docs. |
| [`db_get`](#db_get) | Read one database document by path. |
| [`db_list`](#db_list) | List the documents in a collection, a page at a time. |
| [`db_profiles`](#db_profiles) | Resolve user ids found in an artifact's data, comments or events to names. |
| [`db_query`](#db_query) | Find documents that match filters, optionally sorted. |
| [`db_rules_get`](#db_rules_get) | Read the access rules the artifact's database enforces. |
| [`db_str_replace`](#db_str_replace) | Replace text inside one string field of a document. |
| [`db_usage`](#db_usage) | Count the documents in the database and show its limit. |
| [`db_whoami`](#db_whoami) | The user's id in the artifact's data, and the role the call ran at. |
| [`db_write`](#db_write) | Write up to 50 documents in one all-or-nothing call. |
| [`db_write_files`](#db_write_files) | Write documents held in local JSON files. |
| [`declare_capabilities`](#declare_capabilities) | Set what an artifact's page may use, such as a connector or uploads. |
| [`delete_artifact`](#delete_artifact) | Permanently delete an artifact with every version and file. |
| [`delete_asset`](#delete_asset) | Delete one asset for good. |
| [`describe_capabilities`](#describe_capabilities) | List what a page can do beyond static HTML, or explain how page code uses one capability. |
| [`describe_type`](#describe_type) | Read an artifact type's instructions without creating anything. |
| [`emulator_caller_answers`](#emulator_caller_answers) | Fetch the settings the artifact emulator's set-up needs. |
| [`emulator_files`](#emulator_files) | Fetch the artifact emulator program as a zip. |
| [`emulator_type_files`](#emulator_type_files) | Fetch a type's page, scripts and styles so the emulator can show an artifact made from it. |
| [`get_profile`](#get_profile) | Read the user's public claude.ai profile: pins, collections, and each artifact's review state and counts. |
| [`get_stats`](#get_stats) | Views, copies and hearts for the user's artifacts. |
| [`list_assets`](#list_assets) | List an artifact's assets and how much of its allowance is used. |
| [`list_files`](#list_files) | List the files in an artifact with size, type and sha256. |
| [`list_folders`](#list_folders) | List the user's artifact folders, or what is directly inside one. |
| [`list_types`](#list_types) | List the artifact types this account can create from. |
| [`move_to_folder`](#move_to_folder) | Move artifacts into a private folder, between folders, or out. |
| [`move_to_shared_folder`](#move_to_shared_folder) | Move artifacts into the user's shared folder, giving its members access. |
| [`open_artifact`](#open_artifact) | Show an existing artifact to the user without changing it. |
| [`organize_profile`](#organize_profile) | Arrange the public profile: collections, pins and order. |
| [`pin_artifact`](#pin_artifact) | Pin an artifact to the user's own sidebar. |
| [`read_all_comments`](#read_all_comments) | Read comment threads that read_comments held back. |
| [`read_asset`](#read_asset) | Read one asset. |
| [`read_comments`](#read_comments) | Read the comment threads on an artifact, or one thread in full. |
| [`read_declaration`](#read_declaration) | Read an artifact's contract version, declared capabilities and sharing state. |
| [`read_file`](#read_file) | Read one or several published files. |
| [`read_shared_artifact`](#read_shared_artifact) | Read an artifact that read_artifact refused, usually because others wrote to it. |
| [`reply_comment`](#reply_comment) | Reply in a comment thread on an artifact only the user can open. |
| [`reply_shared_comment`](#reply_shared_comment) | Reply in a comment thread on an artifact other people can open. |
| [`resolve_comment`](#resolve_comment) | Mark a comment thread as resolved. |
| [`stop_sharing`](#stop_sharing) | Make artifacts private, or remove named people's access. |
| [`unpin_artifact`](#unpin_artifact) | Remove an artifact from the user's pinned list. |
| [`unwatch`](#unwatch) | Stop waking this chat for comments on an artifact. |
| [`upload_asset`](#upload_asset) | Add local files to an artifact as assets. |
| [`watch`](#watch) | Wake this chat when the user sends Claude a comment on an artifact. |

## copy_library_asset

Copy a library item into an artifact.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `library` | string | ✅ |  |
| `ids` | string[] | ✅ |  |
| `slug` | string |  |  |
| `base_version` | string |  |  |
| `shared_live` | string |  |  |

## edit_version

Publish a new version by exact text replacement.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `base_version` | string | ✅ |  |
| `edits` | object[] | ✅ | 1-64 old_text / new_text pairs |
| `path` | string |  |  |
| `title` | string |  |  |
| `label` | string |  |  |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |
| `hold` | boolean |  |  |

## get_artifact

Read an artifact's current state without its content.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## get_listing_status

Check whether artifacts are on the public profile.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | string[] | ✅ |  |

## guide

Rules for writing and publishing pages.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `topic` | string (enum) |  |  Values: `pages`, `design`, `editorial`, `diagrams`, `embedding`. |

## list_artifacts

List artifacts the user can open.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  |  |
| `type` | string |  |  |
| `shared_only` | boolean |  |  |
| `by_name` | boolean |  |  |
| `paged` | boolean |  |  |
| `cursor` | string |  |  |
| `limit` | number |  |  |

## publish_files

Publish an artifact from files on disk.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `files` | object[] | ✅ |  |
| `files[].as` | string | ✅ | Served path |
| `files[].path` | string |  | Absolute local path |
| `files[].uri` | string |  | Filled in by the client |
| `title` | string |  |  |
| `icon` | string |  |  |
| `slug` | string |  |  |
| `base_version` | string |  |  |
| `mode` | string (enum) |  |  Values: `patch`, `replace`. |
| `remove` | string[] |  |  |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |
| `capabilities` | object |  |  |
| `contract` | string |  |  |
| `label` | string |  |  |
| `hold` | boolean |  |  |

## publish_version

Publish an artifact from inline HTML.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string | ✅ |  |
| `title` | string |  |  |
| `icon` | string |  |  |
| `slug` | string |  |  |
| `base_version` | string |  |  |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |
| `contract` | string |  |  |
| `deadline` | string |  |  |
| `favicon` | string |  |  |
| `label` | string |  |  |
| `hold` | boolean |  |  |

## read_artifact

Read an artifact's HTML.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `offset` | integer |  |  |
| `limit` | integer |  |  |

## change_details

Change the name or description of artifacts without republishing. The user approves on a card.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__change_details" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | object[] | ✅ | 1-10 |
| `artifacts[].slug` | string | ✅ |  |
| `artifacts[].title` | string |  | Max 280 characters |
| `artifacts[].description` | string |  | Max 280 characters. Empty removes it |

## change_listing

Add artifacts to the public profile, remove them, or set auto-update. Adding makes an artifact public. The user approves on a card.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__change_listing" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | string[] | ✅ | 1-10 slugs |
| `change` | string (enum) | ✅ |  Values: `add`, `remove`, `auto_update_on`, `auto_update_off`. |

## copy_asset

Copy assets from one artifact into another. The destination must declare the assets capability.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__copy_asset" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | Copy into |
| `from` | string | ✅ | Copy from |
| `ids` | string[] |  | 1-10 asset ids |
| `paths` | string[] |  | In place of ids, 1-10 file paths |
| `shared_live` | string |  | Destination's read value when it is shared |
| `artifact_title` | string |  |  |

## copy_file

Copy published files from another artifact as one new version. Never index.html.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__copy_file" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | Copy into |
| `base_version` | string | ✅ | Version being replaced |
| `from_slug` | string | ✅ |  |
| `from_path` | string | ✅ |  |
| `as` | string | ✅ | Path to serve the copy at |
| `more_files` | object[] |  | Up to 5 more |
| `more_files[].from_path` | string | ✅ |  |
| `more_files[].as` | string | ✅ |  |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |

## create_folder

Make a private folder on the user's Artifacts page.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__create_folder" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | 1-200 characters |
| `parent_id` | string |  | An unshared folder to nest it in |

## create_from_type

Create an artifact from a type such as Slides, Design or Docs. It starts empty and returns the type's instructions.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__create_from_type" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | The type's slug |
| `title` | string |  |  |

## db_get

Read one database document by path. A missing or unreadable document returns exists: false.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_get" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `path` | string | ✅ | collection/id |
| `cursor` | string |  |  |
| `as_file` | boolean |  | Save to a file instead of showing it |
| `asLevel` | string (enum) |  | Run as a lower role to test access rules Values: `view`, `interact`, `admin`. |

## db_list

List the documents in a collection, a page at a time.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_list" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `collection` | string | ✅ |  |
| `limit` | integer |  | 1-1000, default 100 |
| `cursor` | string |  |  |
| `as_file` | boolean |  |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_profiles

Resolve user ids found in an artifact's data, comments or events to names.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_profiles" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `ids` | string[] | ✅ | Max 64 |

## db_query

Find documents that match filters, optionally sorted.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_query" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `collection` | string | ✅ |  |
| `where` | object \| object[] |  | Field and value pairs, or a list of field, op and value |
| `orderBy` | string \| object |  | Field name. A leading - sorts descending |
| `limit` | integer |  | 1-1000, default 100 |
| `cursor` | string |  | Unordered queries only |
| `as_file` | boolean |  |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_rules_get

Read the access rules the artifact's database enforces. Editors only.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_rules_get" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_str_replace

Replace text inside one string field of a document. old_str must be unique unless replace_all is set.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_str_replace" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `path` | string | ✅ | collection/id |
| `field` | string | ✅ | Top-level string field |
| `old_str` | string | ✅ |  |
| `new_str` | string | ✅ |  |
| `replace_all` | boolean |  |  |
| `ifVersion` | integer |  | Write only if the document is unchanged |
| `idempotencyKey` | string |  | 16-128 characters |
| `shared_live` | string |  |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_usage

Count the documents in the database and show its limit.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_usage" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_whoami

The user's id in the artifact's data, and the role the call ran at.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_whoami" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_write

Write up to 50 documents in one all-or-nothing call. Existing documents need ifVersion.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_write" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `ops` | object[] | ✅ | 1-50 |
| `ops[].op` | string (enum) | ✅ |  Values: `set`, `merge`, `update`, `delete`. |
| `ops[].path` | string | ✅ |  |
| `ops[].data` | object |  |  |
| `ops[].ifVersion` | integer |  |  |
| `idempotencyKey` | string |  |  |
| `shared_live` | string |  |  |
| `asLevel` | string (enum) |  |  Values: `view`, `interact`, `admin`. |

## db_write_files

Write documents held in local JSON files. All-or-nothing, up to 50 files and 960 KiB a call.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__db_write_files" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `files` | object[] | ✅ | 1-50 |
| `files[].op` | string (enum) | ✅ |  Values: `set`, `merge`, `update`. |
| `files[].path` | string | ✅ | collection/id |
| `files[].file_path` | string |  | Absolute local path |
| `files[].ifVersion` | integer |  |  |
| `files[].uri` | string |  | Filled in by the client |
| `idempotencyKey` | string |  |  |
| `shared_live` | string |  |  |

## declare_capabilities

Set what an artifact's page may use, such as a connector or uploads. Replaces the whole declaration.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__declare_capabilities" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `base_version` | string | ✅ |  |
| `capabilities` | object | ✅ | Settings by capability name. An empty object clears all |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |

## delete_artifact

Permanently delete an artifact with every version and file. The user confirms each call.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__delete_artifact" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `artifact_title` | string | ✅ | Must match the current title |

## delete_asset

Delete one asset for good. Every version of the page that uses it stops loading it.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__delete_asset" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `id` | string | ✅ | The asset's opaque_id |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |

## describe_capabilities

List what a page can do beyond static HTML, or explain how page code uses one capability.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__describe_capabilities" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `capability` | string |  | Omit for the list |
| `slug` | string |  | Answer at this artifact's contract version |
| `types` | boolean |  | Also return type definitions |

## describe_type

Read an artifact type's instructions without creating anything.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__describe_type" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | The type's slug |
| `file` | string |  | Another of the type's files to read |

## emulator_caller_answers

Fetch the settings the artifact emulator's set-up needs. Only when the emulator skill says to.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__emulator_caller_answers" })`

_No arguments._

## emulator_files

Fetch the artifact emulator program as a zip. Only when the emulator skill says to.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__emulator_files" })`

_No arguments._

## emulator_type_files

Fetch a type's page, scripts and styles so the emulator can show an artifact made from it.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__emulator_type_files" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | Slug or claude.ai link |

## get_profile

Read the user's public claude.ai profile: pins, collections, and each artifact's review state and counts.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__get_profile" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `page` | integer |  | 50 artifacts to a page |

## get_stats

Views, copies and hearts for the user's artifacts. With slugs, adds weekly views.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__get_stats" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | string[] |  | 1-10 slugs |
| `page` | integer |  | Not with artifacts |

## list_assets

List an artifact's assets and how much of its allowance is used.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__list_assets" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `limit` | integer |  | 1-5000, default 200 |
| `after` | string |  | Previous page's next value |

## list_files

List the files in an artifact with size, type and sha256.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__list_files" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## list_folders

List the user's artifact folders, or what is directly inside one.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__list_folders" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `folder` | string |  | Folder id or link |
| `artifacts` | string[] |  | Up to 50, to find which folder each is in |
| `shared_only` | boolean |  |  |
| `cursor` | string |  |  |

## list_types

List the artifact types this account can create from.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__list_types" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | Words to match in titles and descriptions |

## move_to_folder

Move artifacts into a private folder, between folders, or out. Never changes who can open them.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__move_to_folder" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `folder_id` | string | ✅ | Folder id, or none |
| `slug` | string |  |  |
| `artifacts` | string[] |  | In place of slug, 1-50 |
| `only_if_in` | string |  | Move only if it is in this folder now |

## move_to_shared_folder

Move artifacts into the user's shared folder, giving its members access. The user approves on a card.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__move_to_shared_folder" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | string[] | ✅ | 1-50 slugs |
| `folder_id` | string | ✅ |  |

## open_artifact

Show an existing artifact to the user without changing it.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__open_artifact" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ | Slug or claude.ai link |

## organize_profile

Arrange the public profile: collections, pins and order. The user approves on a card.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__organize_profile" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `changes` | object[] | ✅ | 1-10, applied in order |
| `changes[].action` | string (enum) | ✅ |  Values: `make_collection`, `make_hidden_collection`, `add_to_collection`, `remove_from_collection`, `rename_collection`, `move_collection`, `hide_collection`, `show_collection`, `delete_collection`, `pin`, `unpin`, `put_in_order`. |
| `changes[].artifacts` | string[] |  | 1-10 slugs |
| `changes[].collection` | string |  | Collection id |
| `changes[].name` | string |  | Max 40 characters |
| `changes[].place` | string (enum) |  |  Values: `earlier`, `later`. |

## pin_artifact

Pin an artifact to the user's own sidebar.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__pin_artifact" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## read_all_comments

Read comment threads that read_comments held back. The user is asked each time.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_all_comments" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `thread` | string |  | Read one thread in full |

## read_asset

Read one asset. Text comes back as text, anything else as base64.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_asset" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `id` | string | ✅ | The asset's opaque_id |
| `max_bytes` | integer |  | Default 1048576, max 4194304 |
| `byte_offset` | integer |  | Read a large file in parts |

## read_comments

Read the comment threads on an artifact, or one thread in full.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_comments" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `thread` | string |  |  |

## read_declaration

Read an artifact's contract version, declared capabilities and sharing state.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_declaration" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## read_file

Read one or several published files.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_file" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `path` | string |  | One served path |
| `paths` | string[] |  | In place of path, 1-32 |
| `offset` | integer |  |  |
| `limit` | integer |  |  |
| `max_bytes` | integer |  | For files that are not text |

## read_shared_artifact

Read an artifact that read_artifact refused, usually because others wrote to it. The user is asked first.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__read_shared_artifact" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `ask_person` | boolean |  | Set only when an answer says to |
| `files` | string[] |  | File names, or * for all text files |
| `path` | string |  |  |
| `offset` | integer |  |  |
| `limit` | integer |  |  |
| `artifact_title` | string |  |  |

## reply_comment

Reply in a comment thread on an artifact only the user can open.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__reply_comment" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `thread` | string | ✅ |  |
| `text` | string | ✅ | Up to 4 KB, light Markdown |
| `continues_reply_id` | string |  | Follow up on Claude's own reply |
| `asked_in` | string |  | Only value: chat |

## reply_shared_comment

Reply in a comment thread on an artifact other people can open. May need approval.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__reply_shared_comment" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `thread` | string | ✅ |  |
| `text` | string | ✅ | Up to 4 KB, light Markdown |
| `shared_live` | string |  |  |
| `continues_reply_id` | string |  |  |
| `asked_in` | string |  | Only value: chat |

## resolve_comment

Mark a comment thread as resolved. Claude cannot reopen it.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__resolve_comment" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `thread` | string | ✅ |  |
| `shared_live` | string |  |  |
| `asked_in` | string |  | Only value: chat |

## stop_sharing

Make artifacts private, or remove named people's access. Never grants access. The user approves on a card.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__stop_sharing" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `artifacts` | string[] | ✅ | 1-10 slugs |
| `people` | string[] |  | Email addresses to remove, max 8. Omit to make private |

## unpin_artifact

Remove an artifact from the user's pinned list.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__unpin_artifact" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## unwatch

Stop waking this chat for comments on an artifact.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__unwatch" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |

## upload_asset

Add local files to an artifact as assets. Up to 25 files and 64 MiB a call.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__upload_asset" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
| `files` | object[] | ✅ | 1-25 |
| `files[].name` | string | ✅ | Its extension sets the type |
| `files[].path` | string |  | Absolute local path |
| `files[].origin` | string (enum) |  | The user attached this file Values: `person`. |
| `files[].uri` | string |  | Filled in by the client |
| `shared_live` | string |  |  |
| `artifact_title` | string |  |  |

## watch

Wake this chat when the user sends Claude a comment on an artifact.

Load first: `ToolSearch({ query: "select:mcp__claude-artifacts__watch" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `slug` | string | ✅ |  |
