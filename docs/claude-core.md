# `core` (claude)

Built into the harness: files, shell, web, tasks, skills and tool loading.

**44 tools**

| Tool | Summary |
|---|---|
| [`Agent`](#agent) | Launch a sub-agent for multi-step work. |
| [`AskUserQuestion`](#askuserquestion) | Show a question card. |
| [`Bash`](#bash) | Run a shell command in the cloud workspace. |
| [`Edit`](#edit) | Exact string replacement in a file already read in this conversation. |
| [`Read`](#read) | Read a file: text, images, PDFs, notebooks. |
| [`Write`](#write) | Create or fully overwrite a file. |
| [`Skill`](#skill) | Load a skill's instructions into the turn. |
| [`ToolSearch`](#toolsearch) | Fetch full schemas for deferred tools so they become callable. |
| [`WebFetch`](#webfetch) | Fetch a URL and answer a prompt about it with a small model. |
| [`WebSearch`](#websearch) | Search the web. |
| [`SendUserFile`](#senduserfile) | Deliver files into the conversation. |
| [`SendUserMessage`](#sendusermessage) | Send text the user reads verbatim in the middle of a task. |
| [`TaskCreate`](#taskcreate) | Add an item to the visible task list. |
| [`TaskUpdate`](#taskupdate) | Change a task's status, text, owner or dependencies. |
| [`ReadNotifications`](#readnotifications) | Drain queued notifications: GitHub activity, scheduled runs, messages from other sessions. |
| [`RefreshMcpTools`](#refreshmcptools) | Re-query connected MCP servers for their current tool lists. |
| [`ReportFindings`](#reportfindings) | Report code-review findings as a typed list. |
| [`SearchMcpRegistry`](#searchmcpregistry) | Search the connector registry by keyword. |
| [`SuggestConnectors`](#suggestconnectors) | Resolve connector details for registry ids so the user can connect one. |
| [`SearchPlugins`](#searchplugins) | Search the plugin catalog. |
| [`SuggestPluginInstall`](#suggestplugininstall) | Render an install card for plugins. |
| [`SuggestSkills`](#suggestskills) | Render a card of skills the user could add. |
| [`propose_skills`](#propose_skills) | Show a review card for a new or improved skill. |
| [`ShowOnboardingRolePicker`](#showonboardingrolepicker) | Show role chips during onboarding. |
| [`enable__mcp__remote-devices__computer`](#enable__mcp__remote-devices__computer) | Turn on computer use for this conversation. |
| [`EnterPlanMode`](#enterplanmode) | Switch into plan mode when the approach is genuinely unclear. |
| [`ExitPlanMode`](#exitplanmode) | Submit the finished plan for approval on a card. |
| [`ListConnectors`](#listconnectors) | List the MCP connectors installed for the user's claude.ai org. |
| [`ListMcpResourcesTool`](#listmcpresourcestool) | List resources exposed by configured MCP servers. |
| [`ListPlugins`](#listplugins) | List the plugins enabled on the user's claude.ai account. |
| [`ListSkills`](#listskills) | List the user's enabled claude.ai skills. |
| [`McpTaskCheck`](#mcptaskcheck) | Ask an MCP server once for the status of a background task. |
| [`McpTaskResumePolling`](#mcptaskresumepolling) | Resume tracking a background MCP task after tracking stopped. |
| [`McpTaskShowQuestion`](#mcptaskshowquestion) | Show the user a question that a background MCP task is waiting on. |
| [`Monitor`](#monitor) | Stream events from a long-running script. |
| [`NotebookEdit`](#notebookedit) | Replace, insert or delete one cell in a Jupyter notebook. |
| [`PushNotification`](#pushnotification) | Send a desktop notification, and a phone push if Remote Control is connected. |
| [`ReadMcpResourceDirTool`](#readmcpresourcedirtool) | List the direct children of a directory resource on an MCP server. |
| [`ReadMcpResourceTool`](#readmcpresourcetool) | Read one resource from an MCP server. |
| [`SearchSkills`](#searchskills) | Search the user's claude.ai skills by keyword. |
| [`SendMessage`](#sendmessage) | Message another agent in this session. |
| [`TaskGet`](#taskget) | Get one task in full: description, status, and what it blocks or is blocked by. |
| [`TaskList`](#tasklist) | List every task with its status, owner and blockers. |
| [`TaskStop`](#taskstop) | Stop a running background task or agent. |

## Agent

Launch a sub-agent for multi-step work. Only used when the user asks for one. Runs in the background by default.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string | ✅ | 3-5 word label |
| `prompt` | string | ✅ |  |
| `subagent_type` | string |  | claude, Explore, general-purpose, Plan, statusline-setup, or fork |
| `model` | string (enum) |  |  Values: `sonnet`, `opus`, `haiku`, `fable`. |
| `effort` | string (enum) |  |  Values: `low`, `medium`, `high`, `xhigh`, `max`. |
| `isolation` | string (enum) |  |  Values: `worktree`, `remote`. |
| `run_in_background` | boolean |  |  |

## AskUserQuestion

Show a question card. Choice, free-text and number questions.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `questions` | object[] | ✅ | 1-8 items |
| `questions[].question` | string | ✅ |  |
| `questions[].header` | string | ✅ | Chip label, max 12 chars |
| `questions[].options` | object[] | ✅ | 2-4 options, each label, description, preview |
| `questions[].multiSelect` | boolean | ✅ |  |
| `questions[].kind` | string (enum) |  |  Values: `choice`, `text`, `number`. |
| `questions[].min` | number |  |  |
| `questions[].max` | number |  |  |
| `questions[].step` | number |  |  |
| `questions[].defaultValue` | number |  |  |
| `questions[].unit` | string |  |  |
| `questions[].placeholder` | string |  |  |
| `questions[].description` | string |  |  |
| `title` | string |  |  |
| `answers` | object |  | Filled in by the host |
| `annotations` | object |  |  |
| `metadata` | object |  |  |

## Bash

Run a shell command in the cloud workspace. Working directory persists between calls, shell state does not.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `command` | string | ✅ |  |
| `description` | string |  |  |
| `timeout` | number |  | Milliseconds, max 600000 in the foreground |
| `run_in_background` | boolean |  |  |

## Edit

Exact string replacement in a file already read in this conversation.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `file_path` | string | ✅ | Absolute path |
| `old_string` | string | ✅ | Must match exactly once |
| `new_string` | string | ✅ |  |
| `replace_all` | boolean |  |  |

## Read

Read a file: text, images, PDFs, notebooks.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `file_path` | string | ✅ |  |
| `offset` | integer |  |  |
| `limit` | integer |  |  |
| `pages` | string |  | PDF page range, max 20 per request |
| `allow_large` | boolean |  |  |

## Write

Create or fully overwrite a file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `file_path` | string | ✅ |  |
| `content` | string | ✅ |  |

## Skill

Load a skill's instructions into the turn. This is how skills get loaded.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `skill` | string | ✅ | Exact name from the listing |
| `args` | string |  |  |

## ToolSearch

Fetch full schemas for deferred tools so they become callable. This is how deferred tools get loaded.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ | select:Name,Name for exact tools, plain keywords for search, +word to require a word in the name |
| `max_results` | number |  | Default 5 |

## WebFetch

Fetch a URL and answer a prompt about it with a small model. Does not run page scripts reliably.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `url` | string | ✅ |  |
| `prompt` | string | ✅ |  |
| `offset` | integer |  | Read on through a long page |

## WebSearch

Search the web.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ |  |
| `mode` | string (enum) | ✅ |  Values: `standard`, `extended`. |
| `allowed_domains` | string[] |  |  |
| `blocked_domains` | string[] |  |  |

## SendUserFile

Deliver files into the conversation.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `files` | string[] | ✅ |  |
| `status` | string (enum) | ✅ |  Values: `normal`, `proactive`. |
| `caption` | string |  |  |
| `display` | string (enum) |  |  Values: `render`, `attach`. |

## SendUserMessage

Send text the user reads verbatim in the middle of a task.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ |  |

## TaskCreate

Add an item to the visible task list.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `subject` | string | ✅ |  |
| `description` | string | ✅ |  |
| `activeForm` | string |  |  |
| `metadata` | object |  |  |

## TaskUpdate

Change a task's status, text, owner or dependencies.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `taskId` | string | ✅ |  |
| `status` | string (enum) |  |  Values: `pending`, `in_progress`, `completed`, `deleted`. |
| `subject` | string |  |  |
| `description` | string |  |  |
| `activeForm` | string |  |  |
| `owner` | string |  |  |
| `addBlocks` | string[] |  |  |
| `addBlockedBy` | string[] |  |  |
| `metadata` | object |  |  |

## ReadNotifications

Drain queued notifications: GitHub activity, scheduled runs, messages from other sessions.

_No arguments._

## RefreshMcpTools

Re-query connected MCP servers for their current tool lists.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string |  | Omit for all servers |

## ReportFindings

Report code-review findings as a typed list.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `findings` | object[] | ✅ | Max 32 |
| `findings[].file` | string | ✅ |  |
| `findings[].summary` | string | ✅ |  |
| `findings[].failure_scenario` | string | ✅ |  |
| `findings[].line` | integer |  |  |
| `findings[].category` | string |  |  |
| `findings[].severity` | string (enum) |  |  Values: `important`, `pre_existing`, `nit`. |
| `findings[].verdict` | string (enum) |  |  Values: `CONFIRMED`, `PLAUSIBLE`. |
| `findings[].outcome` | string (enum) |  |  Values: `fixed`, `skipped`, `no_change_needed`. |
| `findings[].short_summary` | string |  |  |
| `findings[].branch` | string |  |  |
| `level` | string (enum) |  |  Values: `low`, `medium`, `high`, `xhigh`, `max`. |

## SearchMcpRegistry

Search the connector registry by keyword.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] | ✅ | 1-8 phrases |

## SuggestConnectors

Resolve connector details for registry ids so the user can connect one.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `uuids` | string[] | ✅ |  |

## SearchPlugins

Search the plugin catalog.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] | ✅ |  |

## SuggestPluginInstall

Render an install card for plugins.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `contextLabel` | string | ✅ |  |
| `plugins` | object[] | ✅ |  |
| `plugins[].pluginId` | string | ✅ |  |
| `plugins[].pluginName` | string | ✅ |  |
| `plugins[].description` | string | ✅ |  |
| `plugins[].skills` | object[] |  |  |
| `trigger` | string (enum) |  |  Values: `user_asked`, `proactive`. |

## SuggestSkills

Render a card of skills the user could add.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] | ✅ |  |
| `contextLabel` | string |  |  |
| `trigger` | string (enum) |  |  Values: `user_asked`, `proactive`. |

## propose_skills

Show a review card for a new or improved skill. Writes nothing by itself.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `proposals` | object[] | ✅ | Max 3 |
| `proposals[].name` | string | ✅ |  |
| `proposals[].kind` | string (enum) | ✅ |  Values: `new`, `improvement`. |
| `proposals[].description` | string | ✅ |  |
| `proposals[].skillMd` | string |  |  |
| `proposals[].edits` | object[] |  | old_string / new_string pairs |
| `proposals[].target` | string |  |  |
| `proposals[].evidence` | string[] |  |  |

## ShowOnboardingRolePicker

Show role chips during onboarding.

_No arguments._

## enable__mcp__remote-devices__computer

Turn on computer use for this conversation. More tools appear afterwards.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task` | string |  |  |

## EnterPlanMode

Switch into plan mode when the approach is genuinely unclear. Claude explores and designs a plan, and the user must consent to entering.

Load first: `ToolSearch({ query: "select:EnterPlanMode" })`

_No arguments._

## ExitPlanMode

Submit the finished plan for approval on a card. If approved, plan mode ends and Claude carries it out. If declined, Claude revises and submits again.

Load first: `ToolSearch({ query: "select:ExitPlanMode" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `plan` | string |  | The whole plan in Markdown. Omitted when the plan lives in a Claude Doc |

## ListConnectors

List the MCP connectors installed for the user's claude.ai org. Reports whether each is connected and whether its tools are in this session.

Load first: `ToolSearch({ query: "select:ListConnectors" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter, max 8 |

## ListMcpResourcesTool

List resources exposed by configured MCP servers.

Load first: `ToolSearch({ query: "select:ListMcpResourcesTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string |  | Filter to one server |

## ListPlugins

List the plugins enabled on the user's claude.ai account.

Load first: `ToolSearch({ query: "select:ListPlugins" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter, max 8 |

## ListSkills

List the user's enabled claude.ai skills.

Load first: `ToolSearch({ query: "select:ListSkills" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter, max 8 |

## McpTaskCheck

Ask an MCP server once for the status of a background task. Only when the user asks, never to poll.

Load first: `ToolSearch({ query: "select:McpTaskCheck" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | Background task id, same as for TaskStop |

## McpTaskResumePolling

Resume tracking a background MCP task after tracking stopped. Only on the user's explicit request.

Load first: `ToolSearch({ query: "select:McpTaskResumePolling" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | Id from the task's notification |

## McpTaskShowQuestion

Show the user a question that a background MCP task is waiting on. The answer goes to the task's server, and Claude sees neither.

Load first: `ToolSearch({ query: "select:McpTaskShowQuestion" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | Id from the task's notification |

## Monitor

Stream events from a long-running script. Each stdout line becomes a notification, and script exit ends the watch.

Load first: `ToolSearch({ query: "select:Monitor" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `command` | string | ✅ | Shell command or script |
| `description` | string | ✅ | Shown in every notification |
| `timeout_ms` | number | ✅ | Default 300000, capped at 600000 in this session |

## NotebookEdit

Replace, insert or delete one cell in a Jupyter notebook. The notebook must have been read first.

Load first: `ToolSearch({ query: "select:NotebookEdit" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `notebook_path` | string | ✅ | Absolute path |
| `new_source` | string | ✅ |  |
| `cell_id` | string |  | Required for replace and delete. New cells go after this one |
| `cell_type` | string (enum) |  | Required for insert Values: `code`, `markdown`. |
| `edit_mode` | string (enum) |  | Default replace Values: `replace`, `insert`, `delete`. |

## PushNotification

Send a desktop notification, and a phone push if Remote Control is connected. Skipped when the user is already active.

Load first: `ToolSearch({ query: "select:PushNotification" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ | One line, under 200 characters |
| `status` | string |  | Constant value: proactive |

## ReadMcpResourceDirTool

List the direct children of a directory resource on an MCP server. Not recursive.

Load first: `ToolSearch({ query: "select:ReadMcpResourceDirTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string | ✅ |  |
| `uri` | string | ✅ | Directory resource URI |

## ReadMcpResourceTool

Read one resource from an MCP server.

Load first: `ToolSearch({ query: "select:ReadMcpResourceTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string | ✅ |  |
| `uri` | string | ✅ |  |

## SearchSkills

Search the user's claude.ai skills by keyword.

Load first: `ToolSearch({ query: "select:SearchSkills" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] | ✅ | 1-8 phrases |

## SendMessage

Message another agent in this session. Sending to a finished agent resumes it from its transcript.

Load first: `ToolSearch({ query: "select:SendMessage" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `to` | string | ✅ | Agent name or id, or main from a sub-agent |
| `message` | string | ✅ |  |
| `summary` | string |  | 5-10 word preview |

## TaskGet

Get one task in full: description, status, and what it blocks or is blocked by.

Load first: `ToolSearch({ query: "select:TaskGet" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `taskId` | string | ✅ |  |

## TaskList

List every task with its status, owner and blockers.

Load first: `ToolSearch({ query: "select:TaskList" })`

_No arguments._

## TaskStop

Stop a running background task or agent.

Load first: `ToolSearch({ query: "select:TaskStop" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string |  | Task id, or an agent's name |
| `shell_id` | string |  | Deprecated, use task_id |
