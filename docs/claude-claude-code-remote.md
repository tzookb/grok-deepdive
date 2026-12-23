# `claude-code-remote` (claude)

Repos, scheduled tasks and session plumbing.

**14 tools**

| Tool | Summary |
|---|---|
| [`add_repo`](#add_repo) | Attach a GitHub repository to the session. |
| [`list_repos`](#list_repos) | List repositories the user can access. |
| [`register_repo_root`](#register_repo_root) | Load CLAUDE.md, skills and plugins from a cloned repo. |
| [`browser_access_report`](#browser_access_report) | Tally how a CAPTCHA or bot block ended. |
| [`create_trigger`](#create_trigger) | Create a scheduled task. |
| [`send_later`](#send_later) | Schedule a message back into this same chat. |
| [`ask_to_try_chrome_captcha`](#ask_to_try_chrome_captcha) | Ask the user on a card whether Claude may try a CAPTCHA in their own Chrome. |
| [`confirm_repository_trust`](#confirm_repository_trust) | Ask the session owner an in-person trust question about attached repos or connected computers. |
| [`delete_trigger`](#delete_trigger) | Delete a scheduled task. |
| [`fire_trigger`](#fire_trigger) | Run a scheduled task now, outside its schedule. |
| [`list_computer_folders`](#list_computer_folders) | List folders on the user's own computers that this session can ask to use. |
| [`list_triggers`](#list_triggers) | List scheduled tasks with schedule, state and last run. |
| [`request_computer_folder`](#request_computer_folder) | Connect this session to a folder on the user's computer. |
| [`update_trigger`](#update_trigger) | Change a scheduled task in place. |

## add_repo

Attach a GitHub repository to the session.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ |  |
| `repo` | string | ✅ |  |
| `access` | string (enum) |  |  Values: `read`, `push`. |

## list_repos

List repositories the user can access.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  |  |
| `limit` | integer |  | Default 50, max 200 |

## register_repo_root

Load CLAUDE.md, skills and plugins from a cloned repo.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ |  |
| `repo` | string | ✅ |  |
| `directory` | string |  |  |

## browser_access_report

Tally how a CAPTCHA or bot block ended.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `reason` | string (enum) | ✅ |  Values: `verification_not_passed`, `verification_passed`, `other`. |
| `browser` | string (enum) | ✅ |  Values: `cloud`, `chrome`, `built_in`. |
| `site` | string |  |  |
| `captcha_kind` | string (enum) |  |  Values: `interstitial`, `checkbox`, `image_grid`, `slider`, `text`, `press_hold`, `puzzle`, `other`, `unknown`. |
| `cause` | string (enum) |  |  Values: `wrong_answers`, `too_many_rounds`, `site_refused`, `could_not_see`, `controls_failed`, `tool_call_denied`, `out_of_time`, `other`. |
| `provider` | string (enum) |  |  Values: `datadome`, `perimeterx`, `awswaf`, `arkose`, `geetest`, `hcaptcha`, `turnstile`, `recaptcha`, `cloudflare`, `other`, `unknown`. |

## create_trigger

Create a scheduled task. Each run starts a fresh session.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ |  |
| `prompt` | string | ✅ |  |
| `initiation` | string (enum) | ✅ |  Values: `human_request`, `human_schedule`, `own_followup`, `own_initiative`. |
| `cron_expression` | string |  |  |
| `run_once_at` | string |  |  |
| `environment_id` | string |  |  |
| `folders` | string[] |  |  |
| `requires_local_device` | boolean |  |  |
| `permission_mode` | string (enum) |  |  Values: `default`. |
| `notifications` | object |  | push, email |

## send_later

Schedule a message back into this same chat.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ |  |
| `at` | string |  |  |
| `delay_minutes` | integer |  |  |
| `name` | string |  |  |
| `initiation` | string (enum) |  |  Values: `human_request`, `human_schedule`, `own_followup`, `own_initiative`. |
| `requires_local_device` | boolean |  |  |

## ask_to_try_chrome_captcha

Ask the user on a card whether Claude may try a CAPTCHA in their own Chrome. Solves nothing itself.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__ask_to_try_chrome_captcha" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `site` | string | ✅ | Host name only, lower case |

## confirm_repository_trust

Ask the session owner an in-person trust question about attached repos or connected computers.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__confirm_repository_trust" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content_digest` | string | ✅ | 64-character hex digest from the refusal |

## delete_trigger

Delete a scheduled task. This may also erase the chats from its runs.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__delete_trigger" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `trigger_id` | string | ✅ | Starts with trig_ |

## fire_trigger

Run a scheduled task now, outside its schedule.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__fire_trigger" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `trigger_id` | string | ✅ |  |
| `text` | string |  | Extra message for this run, max 64 KiB |

## list_computer_folders

List folders on the user's own computers that this session can ask to use.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__list_computer_folders" })`

_No arguments._

## list_triggers

List scheduled tasks with schedule, state and last run.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__list_triggers" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `limit` | integer |  | Default 20, max 100 |
| `cursor` | string |  |  |
| `enabled` | boolean |  |  |
| `recurring` | boolean |  |  |
| `include_completed` | boolean |  | Include one-shots that already fired |
| `all_in_channel` | boolean |  | Slack channel threads only |

## request_computer_folder

Connect this session to a folder on the user's computer. A person answers every request.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__request_computer_folder" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `environment_id` | string | ✅ |  |
| `computer_name` | string | ✅ |  |
| `folder` | string | ✅ |  |

## update_trigger

Change a scheduled task in place. Only the given fields change.

Load first: `ToolSearch({ query: "select:mcp__claude-code-remote__update_trigger" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `trigger_id` | string | ✅ |  |
| `name` | string |  |  |
| `prompt` | string |  | Replaces the whole prompt |
| `cron_expression` | string |  | 5 fields, UTC unless prefixed with CRON_TZ |
| `run_once_at` | string |  | Clears cron_expression |
| `enabled` | boolean |  |  |
| `model` | string |  | Only on the user's explicit request |
