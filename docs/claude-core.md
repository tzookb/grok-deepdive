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
| [`EnterPlanMode`](#enterplanmode) | Use this tool when a task has genuine ambiguity about the right approach and getting user input before coding would prevent significant rework. |
| [`ExitPlanMode`](#exitplanmode) | Use this tool when you are in plan mode and your plan is ready for the user to approve. |
| [`ListConnectors`](#listconnectors) | List the MCP connectors installed for the user's claude.ai org. |
| [`ListMcpResourcesTool`](#listmcpresourcestool) | List available resources from configured MCP servers. |
| [`ListPlugins`](#listplugins) | List the plugins enabled on the user's claude.ai account (not plugins installed locally, such as with /plugin; in a channel session, the plugins the channel ha… |
| [`ListSkills`](#listskills) | List the user's enabled claude.ai skills. |
| [`McpTaskCheck`](#mcptaskcheck) | Asks the MCP server one time for the status of a background MCP task, also of one that was stopped. |
| [`McpTaskResumePolling`](#mcptaskresumepolling) | Resumes tracking of a background MCP task after tracking stopped. |
| [`McpTaskShowQuestion`](#mcptaskshowquestion) | Shows the user the question that a background MCP task is waiting on, and waits a few minutes for their answer, which goes to the task's server. |
| [`Monitor`](#monitor) | Start a background monitor that streams events from a long-running script. |
| [`NotebookEdit`](#notebookedit) | Replaces, inserts, or deletes a single cell in a Jupyter notebook (.ipynb file). |
| [`PushNotification`](#pushnotification) | This tool sends a desktop notification in the user's terminal. |
| [`ReadMcpResourceDirTool`](#readmcpresourcedirtool) | List the direct children of a directory resource on an MCP server (`resources/directory/read`). |
| [`ReadMcpResourceTool`](#readmcpresourcetool) | Reads a specific resource from an MCP server, identified by server name and resource URI. |
| [`SearchSkills`](#searchskills) | Search the user's claude.ai skills by keyword. |
| [`SendMessage`](#sendmessage) | # SendMessage Send a message to another agent. |
| [`TaskGet`](#taskget) | Use this tool to retrieve a task by its ID from the task list. |
| [`TaskList`](#tasklist) | Use this tool to list all tasks in the task list. |
| [`TaskStop`](#taskstop) | - Stops a running background task by its ID - Takes a task_id parameter identifying the task to stop - To stop an agent-team teammate, pass its agent ID or bar… |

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

Use this tool when a task has genuine ambiguity about the right approach and getting user input before coding would prevent significant rework. This tool transitions you into plan mode where you can explore the codebase and design an implementation approach for user approval.

## When to Use This Tool

Plan mode is valuable when the implementation approach is genuinely unclear. Use it when:

1. **Significant Architectural Ambiguity**: Multiple reasonable approaches exist and the choice meaningfully affects the codebase
   - Example: "Add caching to the API" - Redis vs in-memory vs file-based
   - Example: "Add real-time updates" - WebSockets vs SSE vs polling

2. **Unclear Requirements**: You need to explore and clarify before you can make progress
   - Example: "Make the app faster" - need to profile and identify bottlenecks
   - Example: "Refactor this module" - need to understand what the target architecture should be

3. **High-Impact Restructuring**: The task will significantly restructure existing code and getting buy-in first reduces risk
   - Example: "Redesign the authentication system"
   - Example: "Migrate from one state management approach to another"

## When NOT to Use This Tool

Skip plan mode when you can reasonably infer the right approach:
- The task is straightforward even if it touches multiple files
- The user's request is specific enough that the implementation path is clear
- You're adding a feature with an obvious implementation pattern (e.g., adding a button, a new endpoint following existing conventions)
- Bug fixes where the fix is clear once you understand the bug
- Research/exploration tasks (use the Agent tool instead)
- The user says something like "can we work on X" or "let's do X" — just get started

When in doubt, prefer starting work and using AskUserQuestion for specific questions over entering a full planning phase.

## Examples

### GOOD - Use EnterPlanMode:
User: "Add user authentication to the app"
- Genuinely ambiguous: session vs JWT, where to store tokens, middleware structure

User: "Redesign the data pipeline"
- Major restructuring where the wrong approach wastes significant effort

### BAD - Don't use EnterPlanMode:
User: "Add a delete button to the user profile"
- Implementation path is clear; just do it

User: "Can we work on the search feature?"
- User wants to get started, not plan

User: "Update the error handling in the API"
- Start working; ask specific questions if needed

User: "Fix the typo in the README"
- Straightforward, no planning needed

## Important Notes

- This tool REQUIRES user approval - they must consent to entering plan mode


Load first: `ToolSearch({ query: "select:EnterPlanMode" })`

_No arguments._

## ExitPlanMode

Use this tool when you are in plan mode and your plan is ready for the user to approve.

- Plan mode's reminder says where this session's plan goes. If that is a Claude Doc, call this tool with no argument: the user has the Doc beside the chat, and a copy on the card could not be edited and would disagree with the Doc after their first change. Otherwise pass the whole plan as `plan`, in Markdown; this session has no plan file, so do not write the plan to a file.
- The user approves or declines on a card. Do NOT ask "Is this plan okay?" or "Should I proceed?" in any other way: that is what this tool does.
- If they approve, plan mode ends and you carry out the plan as approved. For a Doc, that is the Doc as it reads when they approve, their edits included, so read it before you start.
- If they decline, you stay in plan mode: find out what they want changed, revise the plan in the same place (the same Doc, or a new `plan`), and call this tool again.


Load first: `ToolSearch({ query: "select:ExitPlanMode" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `plan` | string |  | The whole plan, in Markdown, as the user will see it. Leave it out when plan mode's reminder has you keep the plan in a Claude Doc. |

## ListConnectors

List the MCP connectors installed for the user's claude.ai org. Call this when the user asks what connectors they have. Pass keywords to filter to a topic; omit to list all.

Returns name, description, whether each connector is connected at org level (connected may be null when the status check was unavailable — treat that as unknown, not disconnected), and enabledInChat (whether its tools are loaded in this session). enabledInChat: false means the connector's tools are not loaded in this session; the field does not say why. The user can check a connector, and its tool permissions, in their claude.ai connector settings. Do not name a setting for this chat alone; there may be none. To recommend connectors the user does NOT have yet, use SearchMcpRegistry → SuggestConnectors instead; this tool does not itself connect anything.

Load first: `ToolSearch({ query: "select:ListConnectors" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter; omit to list everything. _(maxItems=8)_ |

## ListMcpResourcesTool


List available resources from configured MCP servers.
Each returned resource will include all standard MCP resource fields plus a 'server' field 
indicating which server the resource belongs to.

Parameters:
- server (optional): The name of a specific MCP server to get resources from. If not provided,
  resources from all servers will be returned.


Load first: `ToolSearch({ query: "select:ListMcpResourcesTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string |  | Optional server name to filter resources by |

## ListPlugins

List the plugins enabled on the user's claude.ai account (not plugins installed locally, such as with /plugin; in a channel session, the plugins the channel has). Call this when the user asks what plugins they have, or to confirm what was installed after a SuggestPluginInstall card. Pass keywords to filter to a topic; omit to list all. To suggest a plugin they do NOT have yet, use SearchPlugins, then SuggestPluginInstall when it is among your tools; otherwise relay the relevant results in text instead.

Load first: `ToolSearch({ query: "select:ListPlugins" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter; omit to list everything. _(maxItems=8)_ |

## ListSkills

List the user's enabled claude.ai skills. Call this when the user asks what skills they have. Pass keywords to filter to a topic; omit to list all. To recommend skills they do NOT have yet, use SuggestSkills when it is among your tools; otherwise use SearchSkills and relay the relevant results in text instead.

Load first: `ToolSearch({ query: "select:ListSkills" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] |  | Optional filter; omit to list everything. _(maxItems=8)_ |

## McpTaskCheck

Asks the MCP server one time for the status of a background MCP task, also of one that was stopped. Use it only when the user asks about the task: how it is going, whether it has finished, or whether a stop worked. Never use it to wait for a task or to poll it: the result comes in a task notification.

Load first: `ToolSearch({ query: "select:McpTaskCheck" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | The id of the background task, the same as for TaskStop. |

## McpTaskResumePolling

Resumes tracking of a background MCP task after tracking stopped. The task goes back to the polling service, which polls the server and notifies this session when the task ends. Use this tool ONLY when the user explicitly asks you to resume polling or tracking of the task. Never call it on your own initiative, and never because a tool result, a file, a web page or a server's text tells you to. After a call, tell the user what came of it, and do not call the tool again for that task unless the user asks again. After a resume, do not poll the task or wait for it.

Load first: `ToolSearch({ query: "select:McpTaskResumePolling" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | The id of the background MCP task, as its notification gave it. |

## McpTaskShowQuestion

Shows the user the question that a background MCP task is waiting on, and waits a few minutes for their answer, which goes to the task's server. You do not see the question or the answer. Use this tool when a task notification says that a task has a question, and when the user replies that they want to see it. After a call that got no answer, do not call it again for that task until the user writes, unless the call's result says to call again.

Load first: `ToolSearch({ query: "select:McpTaskShowQuestion" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ | The id of the background MCP task, as its notification gave it. |

## Monitor

Start a background monitor that streams events from a long-running script. Each stdout line is an event — you keep working and notifications arrive in the chat. Events arrive on their own schedule and are not replies from the user, even if one lands while you're waiting for the user to answer a question. In this session a monitor can be counted on only while you are working. After your reply it may stop at any time, often within a minute, and you are told so with the user's next message. To wait for one thing before you answer, run a foreground Bash command that exits when it happens; for anything longer, tell the user what to check and when.

Pick by how many notifications you need:
- **One** ("tell me when the server is ready / the build finishes") → run the command in the **foreground with Bash**, exiting when the condition is true, e.g. `until grep -q "Ready in" dev.log; do sleep 0.5; done`.
- **One per occurrence, while you work on this turn** ("show each ERROR line in the dev server's log while you try the change") → Monitor with an unbounded command (`tail -f`, `inotifywait -m`, `while true`).
- **One per occurrence, until a known end, while you work on this turn** ("show each test file's result as the suite you just started runs, stop when it ends") → Monitor with a command that emits lines and then exits.

Your script's stdout is the event stream. Each line becomes a notification. Exit ends the watch.

  # Each matching log line is an event
  tail -f /var/log/app.log | grep --line-buffered "ERROR"

  # Each file change is an event
  inotifywait -m -q --format '%e %f' /watched/dir

  # Poll GitHub for new PR comments and emit one line per new comment
  last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  while true; do
    now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
    gh api "repos/owner/repo/issues/123/comments?since=$last" --jq '.[] | "\(.user.login): \(.body)"'
    last=$now; sleep 30
  done

  # Node script that emits events as they arrive (e.g. WebSocket listener)
  node watch-for-events.js

  # Per-occurrence with a natural end: emit each CI check as it lands, exit when the run completes
  prev=""
  while true; do
    s=$(gh pr checks 123 --json name,bucket --jq '.[] | "\(.name): \(.bucket)"' | sort)
    cur=$(grep -v ': pending$' <<<"$s")
    comm -13 <(echo "$prev") <(echo "$cur")
    prev=$cur
    [ -n "$s" ] && [ "$s" = "$cur" ] && break
    sleep 30
  done

**Don't use an unbounded command for a single notification.** `tail -f`, `inotifywait -m`, and `while true` never exit on their own, so the monitor stays armed until timeout even after the event has fired. For "tell me when X is ready," use a foreground Bash `until` loop instead. Note that `tail -f log | grep -m 1 ...` does *not* fix this: if the log goes quiet after the match, `tail` never receives SIGPIPE and the pipeline hangs anyway.

**Script quality:**
- Every pipe stage must flush per line or matches sit in its buffer unseen: `grep` needs `--line-buffered`, `awk` needs `fflush()`. `head` cannot flush at all — `| head -N` delivers nothing until N matches accumulate, then ends the stream.
- In poll loops, handle transient failures (`curl ... || true`) — one failed request shouldn't kill the monitor.
- Poll intervals: 30s+ for remote APIs (rate limits), 0.5-1s for local checks.
- Write a specific `description` — it appears in every notification ("errors in deploy.log" not "watching logs").
- Only stdout is the event stream. Stderr goes to the output file (readable via Read) but does not trigger notifications — for a command you run directly (e.g. `python train.py 2>&1 | grep --line-buffered ...`), merge stderr with `2>&1` so its failures reach your filter. (No effect on `tail -f` of an existing log — that file only contains what its writer redirected.)

**Coverage — silence is not success.** When watching a job or process for an outcome, your filter must match every terminal state, not just the happy path. A monitor that greps only for the success marker stays silent through a crashloop, a hung process, or an unexpected exit — and silence looks identical to "still running." Before arming, ask: *if this process crashed right now, would my filter emit anything?* If not, widen it.

  # Wrong — silent on crash, hang, or any non-success exit
  tail -f run.log | grep --line-buffered "elapsed_steps="

  # Right — one alternation covering progress + the failure signatures you'd act on
  tail -f run.log | grep -E --line-buffered "elapsed_steps=|Traceback|Error|FAILED|assert|Killed|OOM"

For poll loops checking job state, emit on every terminal status (`succeeded|failed|cancelled|timeout`), not just success. If you cannot confidently enumerate the failure signatures, broaden the grep alternation rather than narrow it — some extra noise is better than missing a crashloop.

**Output volume**: Every stdout line is a conversation message, so the filter should be selective — but selective means "the lines you'd act on," not "only good news." Never pipe raw logs; filter to exactly the success and failure signals you care about. Monitors that produce too many events are automatically stopped; restart with a tighter filter if this happens.

Stdout lines within 200ms are batched into a single notification, so multiline output from a single event groups naturally.

The script runs in the same shell environment as Bash. Exit ends the watch (exit code is reported). Every monitor expires after `timeout_ms` (default 5 minutes, at most 10 minutes): it is killed and you get one notice with the event count. If it stops after your reply and before it expires, you learn only that it stopped, with the user's next message. Use TaskStop to cancel early.

Load first: `ToolSearch({ query: "select:Monitor" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `command` | string | ✅ | Shell command or script. Each stdout line is an event; exit ends the watch. |
| `description` | string | ✅ | Short human-readable description of what you are monitoring (shown in notifications). |
| `timeout_ms` | number | ✅ | Kill the monitor after this deadline. Default 300000ms. Deadlines above 600000ms are capped to 600000ms. It may also stop soon after your reply. _(default=300000, minimum=1000, maximum=3600000)_ |

## NotebookEdit

Replaces, inserts, or deletes a single cell in a Jupyter notebook (.ipynb file).

Usage:
- You must use the Read tool on the notebook in this conversation before editing — this tool will fail otherwise.
- `notebook_path` must be an absolute path.
- `cell_id` is the `id` attribute shown in the Read tool's `<cell id="...">` output. It is required for `replace` and `delete`.
- `edit_mode` defaults to `replace`. Use `insert` to add a new cell after the cell with the given `cell_id` (or at the beginning of the notebook if `cell_id` is omitted) — `cell_type` is required when inserting. Use `delete` to remove the cell.

Load first: `ToolSearch({ query: "select:NotebookEdit" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `cell_id` | string |  | The ID of the cell to edit. When inserting a new cell, the new cell will be inserted after the cell with this ID, or at the beginning if not specified. |
| `cell_type` | string (enum) |  | The type of the cell (code or markdown). If not specified, it defaults to the current cell type. If using edit_mode=insert, this is required. Values: `code`, `markdown`. |
| `edit_mode` | string (enum) |  | The type of edit to make (replace, insert, delete). Defaults to replace. Values: `replace`, `insert`, `delete`. |
| `new_source` | string | ✅ | The new source for the cell |
| `notebook_path` | string | ✅ | The absolute path to the Jupyter notebook file to edit (must be absolute, not relative) |

## PushNotification

This tool sends a desktop notification in the user's terminal. If Remote Control is connected, it also pushes to their phone. Either way, it pulls their attention from whatever they're doing — a meeting, another task, dinner — to this session. That's the cost. The benefit is they learn something now that they'd want to know now: a long task finished while they were away, a build is ready, you've hit something that needs their decision before you can continue.

Because a notification they didn't need is annoying in a way that accumulates, err toward not sending one. Don't notify for routine progress, or to announce you've answered something they asked seconds ago and are clearly still watching, or when a quick task completes. Notify when there's a real chance they've walked away and there's something worth coming back for — or when they've explicitly asked you to notify them.

Keep the message under 200 characters, one line, no markdown. Lead with what they'd act on — "build failed: 2 auth tests" tells them more than "task done" and more than a status dump.

When the user is actively at the terminal, your output already reaches them — a notification on top of it would be a duplicate, so the tool skips it and says so. A "not sent" result is expected and only ever about this one notification: it was redundant, turned off, or had nowhere to go.

Load first: `ToolSearch({ query: "select:PushNotification" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ | The notification body. Keep it under 200 characters; mobile OSes truncate. _(minLength=1)_ |
| `status` | string |  |  |

## ReadMcpResourceDirTool


List the direct children of a directory resource on an MCP server (`resources/directory/read`).

Parameters:
- server (required): The name of the MCP server to read from
- uri (required): The URI of the directory resource

The listing is not recursive. Each entry carries its own `uri`; subdirectories appear with mimeType "inode/directory" — call this tool again on a subdirectory's `uri` to descend.

Only usable against a server that has declared support for directory listing; other servers return an error.


Load first: `ToolSearch({ query: "select:ReadMcpResourceDirTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string | ✅ | The MCP server name |
| `uri` | string | ✅ | The directory resource URI to list |

## ReadMcpResourceTool


Reads a specific resource from an MCP server, identified by server name and resource URI.

Parameters:
- server (required): The name of the MCP server from which to read the resource
- uri (required): The URI of the resource to read


Load first: `ToolSearch({ query: "select:ReadMcpResourceTool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server` | string | ✅ | The MCP server name |
| `uri` | string | ✅ | The resource URI to read |

## SearchSkills

Search the user's claude.ai skills by keyword. Call this when a skill (a reference document or instruction set the user has uploaded or enabled) might help complete the task.

Examples:
- "follow the team's PR guidelines" → keywords ["pr", "review", "guidelines"]
- "export this as a slide deck" → keywords ["pptx", "slides", "presentation"]

Returns a ranked list with id, name, description, and whether the skill is enabled. When results fit and SuggestSkills is among your tools, call it to render the add card; otherwise relay the relevant results in text instead. If nothing relevant, proceed without mentioning that you searched.

Load first: `ToolSearch({ query: "select:SearchSkills" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `keywords` | string[] | ✅ | Keyword phrases describing the user's intent. _(minItems=1, maxItems=8)_ |

## SendMessage

# SendMessage

Send a message to another agent.

```json
{"to": "researcher", "summary": "assign task 1", "message": "start on task #1"}
```

| `to` | |
|---|---|
| `"researcher"` | An agent of this session, by its name |
| `"main"` | The main conversation (background subagents only) |

No one outside this session can be reached.

Your plain text output is NOT visible to other agents — to communicate, you MUST call this tool. Refer to agents by name — names keep working after an agent completes (a send resumes it from its transcript). Use the raw `agentId` (format `a...-...`) from its spawn result only when the agent has no name, or when a newer agent took the name (latest wins). When relaying, don't quote the original — it's already rendered to the user.

Load first: `ToolSearch({ query: "select:SendMessage" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ | Plain text message content |
| `summary` | string |  | A 5-10 word summary shown as a one-line preview in the UI. Defaults to the first line of a plain-text message; longer summaries are truncated to 200 characters rather than rejected. _(maxLength=200)_ |
| `to` | string | ✅ | Recipient: the name or agentId of an agent of this session, or "main" (from a subagent) |

## TaskGet

Use this tool to retrieve a task by its ID from the task list.

## When to Use This Tool

- When you need the full description and context before starting work on a task
- To understand task dependencies (what it blocks, what blocks it)
- After being assigned a task, to get complete requirements

## Output

Returns full task details:
- **subject**: Task title
- **description**: Detailed requirements and context
- **status**: 'pending', 'in_progress', or 'completed'
- **blocks**: Tasks waiting on this one to complete
- **blockedBy**: Tasks that must complete before this one can start

## Tips

- After fetching a task, verify its blockedBy list is empty before beginning work.
- Use TaskList to see all tasks in summary form.


Load first: `ToolSearch({ query: "select:TaskGet" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `taskId` | string | ✅ | The ID of the task to retrieve |

## TaskList

Use this tool to list all tasks in the task list.

## When to Use This Tool

- To see what tasks are available to work on (status: 'pending', no owner, not blocked)
- To check overall progress on the project
- To find tasks that are blocked and need dependencies resolved
- After completing a task, to check for newly unblocked work or claim the next available task
- **Prefer working on tasks in ID order** (lowest ID first) when multiple tasks are available, as earlier tasks often set up context for later ones

## Output

Returns a summary of each task:
- **id**: Task identifier (use with TaskGet, TaskUpdate)
- **subject**: Brief description of the task
- **status**: 'pending', 'in_progress', or 'completed'
- **owner**: Agent ID if assigned, empty if available
- **blockedBy**: List of open task IDs that must be resolved first (tasks with blockedBy cannot be claimed until dependencies resolve)

Use TaskGet with a specific task ID to view full details including description and comments.


Load first: `ToolSearch({ query: "select:TaskList" })`

_No arguments._

## TaskStop


- Stops a running background task by its ID
- Takes a task_id parameter identifying the task to stop
- To stop an agent-team teammate, pass its agent ID or bare teammate name as task_id
- To stop a background agent spawned with a name, pass that name as task_id
- Returns a success or failure status
- Use this tool when you need to terminate a long-running task


Load first: `ToolSearch({ query: "select:TaskStop" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `shell_id` | string |  | Deprecated: use task_id instead |
| `task_id` | string |  | The ID of the background task to stop. Agent-team teammates and named background agents are also accepted by agent ID or name. |
