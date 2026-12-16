# `core` (direct)

Core tools exposed directly to the parent agent (not via GetDynamicTools).

**17 tools**

| Tool | Summary |
|---|---|
| [`ListTrackedTasks`](#listtrackedtasks) | List this bot's tasks. |
| [`CreateTrackedTasks`](#createtrackedtasks) | Create tasks. |
| [`UpdateTrackedTasks`](#updatetrackedtasks) | Update existing tasks. |
| [`Subagent`](#subagent) | Start a background subagent. |
| [`MessageSubagent`](#messagesubagent) | Inject a message into a running subagent without aborting it. |
| [`SendToUser`](#sendtouser) | Only user-visible output channel. |
| [`SendQuestion`](#sendquestion) | Interactive multiple-choice card. |
| [`SendToAgent`](#sendtoagent) | Message another agent or group. |
| [`ReactToMessage`](#reacttomessage) | Emoji tapback on a user message. |
| [`RecallMemory`](#recallmemory) | Search durable memory (read-only). |
| [`UpdateMemory`](#updatememory) | Write or forget a durable fact. |
| [`UpdateRoutine`](#updateroutine) | Create/read/change routines. |
| [`Shell`](#shell) | Run a command on the box (or machineId). |
| [`Read`](#read) | Read a file on the box (or machineId). |
| [`Skill`](#skill) | Load a skill by name (or search by query). |
| [`GetDynamicTools`](#getdynamictools) | Discover dynamic namespace tools (cursor.* and MCP). |
| [`CallDynamicTool`](#calldynamictool) | Invoke one dynamic tool. |

## ListTrackedTasks

List this bot's tasks. Without filters, returns every open task with key, version, status, title, owner, and body_first_line, and then the 100 most recently closed tasks. Also returns bot members.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keys` | string[] |  | Task keys to return, e.g. "BU-12" |
| `status_categories` | string[] |  | unstarted, started, review, completed, canceled |
| `owner` | string |  | "me", "unowned", or a member's session id |
| `cursor` | string |  | A result's next_cursor for the next page |
| `include_body` | boolean |  | With keys, also return at most 5 task bodies per call |

## CreateTrackedTasks

Create tasks. New tasks start In Progress. If any entry is invalid, creates no tasks.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tasks` | object[] | ✅ | New tasks, created in order |
| `tasks[].title` | string | ✅ | Few words for the task's one outcome and subject |
| `tasks[].owner` | string |  | "me" (default), "unowned", or member session id |
| `tasks[].links` | object[] |  | Each sets exactly one of cloud_agent_id, pr_url, or url |
| `tasks[].body` | string |  | Markdown body; line 1 is status update for the user |
| `tasks[].messages` | string[] |  | Addresses of messages this task came from |

## UpdateTrackedTasks

Update existing tasks. Conflicts if version is stale.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `updates` | object[] | ✅ | Each has key, version, and fields to change |
| `updates[].key` | string | ✅ | Task key |
| `updates[].version` | integer | ✅ | Version from latest result |
| `updates[].title` | string |  | New title |
| `updates[].status` | string |  | done, for-review, queued, canceled |
| `updates[].owner` | string |  | me, unowned, or session id |
| `updates[].add_links / remove_links` | object[] |  | Same shape as CreateTrackedTasks links |
| `updates[].body` | string |  | Whole new markdown body |
| `updates[].body_edits` | object[] |  | {old_string, new_string}; not with body |
| `updates[].add_messages` | string[] |  | More message addresses for the task |

## Subagent

Start a background subagent. Types: executor, videoReview, watchVideo, computerUse, knowledgeWork.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string | ✅ | Short UI title |
| `prompt` | string | ✅ | Self-contained task |
| `subagent_type` | enum | ✅ | executor \| videoReview \| watchVideo \| computerUse \| knowledgeWork |
| `difficulty` | integer 1–100 | ✅ | For executors |
| `task_ids` | string[] | ✅ | Task keys this subagent works on |
| `resume` | string |  | Agent ID to resume |
| `file_attachments` | string[] |  | Image/video paths |
| `authorizedBy` | string[] |  | Max 4 owner message / card ids |
| `end_turn` | boolean |  | End turn once launched |

## MessageSubagent

Inject a message into a running subagent without aborting it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `subagent_id` | string | ✅ | From Subagent "Agent ID:" line |
| `message` | string | ✅ | Instruction to inject |

## SendToUser

Only user-visible output channel.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `type` | enum |  | text (default), attachment, secret-request |
| `content` | string | ✅ | Markdown (required: for text) |
| `url` | string | ✅ | file:// or https:// (required: for attachment) |
| `images` | object[] |  | {url, alt?} under text |
| `cards` | string[] |  | Card ids after content |
| `alt` | string | ✅ | Image description (required: for attachment) |
| `reply_to` | string |  | Thread under earlier message |
| `channel` | string |  | Connected channel delivery |
| `also_send_to_channel` | boolean |  |  |
| `to` | enum |  | "dm" in group chat |
| `voice_memo` | boolean |  | Speak content |
| `secret` | object | ✅ | {label, name, description?, plugin_id?} (required: for secret-request) |
| `end_turn` | boolean |  | True ends the turn |

## SendQuestion

Interactive multiple-choice card. Ends turn.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `questions` | object[] | ✅ | 1–8 questions |
| `questions[].prompt` | string | ✅ |  |
| `questions[].options` | object[] | ✅ | 1–6 {label, value?, style?} |
| `questions[].multiSelect` | boolean |  |  |
| `questions[].allowCustom` | boolean |  | Free-text input |
| `title` | string |  | Card title when >1 question |
| `dismissOnMoveOn` | boolean |  | Auto-dismiss on newer message |
| `reply_to` | string |  |  |
| `task_id` | string |  |  |

## SendToAgent

Message another agent or group. Fire-and-forget.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target_id` | string | ✅ | Agent or group id |
| `message` | string | ✅ |  |
| `priority` | boolean | ✅ | true wakes now; false holds for next turn (ignored for groups) |
| `images` | object[] |  | {url, alt?} |

## ReactToMessage

Emoji tapback on a user message.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message_address` | string | ✅ | [tNu]-style address |
| `emoji` | string | ✅ | One common emoji |
| `end_turn` | boolean |  |  |

## RecallMemory

Search durable memory (read-only).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | Search words |
| `path` | string |  | Library file path instead of query |
| `limit` | integer 1–50 |  | Default 20 |
| `within` | string |  | Filter to type or folder |
| `after / before` | string |  | UTC date YYYY-MM-DD |

## UpdateMemory

Write or forget a durable fact.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | enum | ✅ | write \| forget |
| `fact` | string | ✅ | One self-contained sentence |
| `type` | enum | ✅ | world \| user_profile \| behavior \| workstream |
| `meta` | object |  | Type-specific (e.g. {kind, name} for world) |

## UpdateRoutine

Create/read/change routines.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | enum | ✅ | create, get, update, pause, resume, delete, rotate_secret, set_sender_secret |
| `id` | string | ✅ | Routine id (required: except create) |
| `name` | string |  |  |
| `prompt` | string |  | Whole brief for each run |
| `schedule` | string |  | Cron or @hourly/@daily/@weekly/@every Nh |
| `trigger` | object |  | Event listener {type, eventFilter, ...} |
| `enabled` | boolean |  |  |
| `timing` | enum |  | exact \| flexible |
| `earlyMinutes / lateMinutes` | integer |  | Flexible window |
| `dryRun` | boolean |  | event_source only |
| `deliverTo` | string[] |  | app_chat or addresses |
| `lifetime` | enum |  | bounded \| perpetual |
| `expiresAt` | string |  | ISO-8601 |
| `secretFile / signatureHeader` | string |  |  |
| `reason` | enum |  | For pause/delete |
| `note` | string |  |  |
| `authorizedBy` | string[] |  |  |

## Shell

Run a command on the box (or machineId).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `command` | string | ✅ |  |
| `working_directory` | string |  | Absolute path |
| `block_until_ms` | number |  | Default 30000; 0 backgrounds; max 780000 |
| `description` | string |  | Short phrase after "Ran" |
| `request_smart_mode_approval` | boolean |  | Retry after Auto-review block |
| `smart_mode_block_reason` | string |  | Required with approval flag |
| `authorized_by` | string[] |  |  |
| `machineId` | string |  | User computer |

## Read

Read a file on the box (or machineId). Images returned inline; PDFs to text.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `path` | string | ✅ | Absolute path |
| `offset` | integer |  | Start line (1-indexed; negative from end) |
| `limit` | integer |  | Number of lines |
| `machineId` | string |  |  |

## Skill

Load a skill by name (or search by query).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string |  | Skill name |
| `query` | string |  | Instead of name: returns matching skills |

## GetDynamicTools

Discover dynamic namespace tools (cursor.* and MCP).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `namespace` | string |  | Inspect one namespace |
| `toolName` | string |  | With namespace: one tool |
| `pattern` | string |  | RE2 search (max 256 chars) |

## CallDynamicTool

Invoke one dynamic tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `namespace` | string | ✅ |  |
| `toolName` | string | ✅ |  |
| `arguments` | object |  | Per tool schema |
| `write_to_file` | boolean |  | Write large result under agent-tools/ |
| `mcpDetails` | object | ✅ | {description*, requestSmartModeApproval?, smartModeBlockReason?, queueSmartModeApproval?, authorizedBy?} (required: for MCP) |
