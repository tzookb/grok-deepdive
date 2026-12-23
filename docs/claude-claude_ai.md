# `claude_ai` (claude)

Claude app features: past chats, library, location, elections and settings.

**15 tools**

| Tool | Summary |
|---|---|
| [`approximate_location`](#approximate_location) | City, region and country from the latest message. |
| [`conversation_search`](#conversation_search) | Search past chats by keyword. |
| [`recent_chats`](#recent_chats) | List recently updated chats. |
| [`read_conversation`](#read_conversation) | Open one past chat near a search hit. |
| [`rename_conversation`](#rename_conversation) | Set this chat's title, only when asked. |
| [`end_conversation`](#end_conversation) | End the chat after sustained abuse or on request. |
| [`current_time`](#current_time) | Current date and time with UTC offset. |
| [`image_search`](#image_search) | Find images on the web and show them inline. |
| [`launch_extended_search_task`](#launch_extended_search_task) | Start an Advanced Research run. |
| [`read_research_report`](#read_research_report) | Read a finished research report. |
| [`personal_finance_guide`](#personal_finance_guide) | Guidance on how to talk about the user's money. |
| [`search_library_asset`](#search_library_asset) | Search ready-made explainer animations. |
| [`show_recommendation_cards`](#show_recommendation_cards) | Recommend Claude apps or extensions. |
| [`us_election_info`](#us_election_info) | US voting rules, dates and live results. |
| [`propose_setting_change`](#propose_setting_change) | Propose a new value for the preferred browser or the saved instructions. |

## approximate_location

City, region and country from the latest message.

_No arguments._

## conversation_search

Search past chats by keyword.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ |  |
| `max_results` | integer |  | 1-10 |
| `within_conversation_id` | string |  |  |

## recent_chats

List recently updated chats.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `n` | integer |  | 1-20 |
| `before` | string |  |  |
| `after` | string |  |  |

## read_conversation

Open one past chat near a search hit.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `conversation_id` | string | ✅ |  |
| `page_token` | string |  |  |
| `max_turns` | integer |  | Max 50 |

## rename_conversation

Set this chat's title, only when asked.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `title` | string | ✅ |  |

## end_conversation

End the chat after sustained abuse or on request.

_No arguments._

## current_time

Current date and time with UTC offset.

_No arguments._

## image_search

Find images on the web and show them inline.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ |  |
| `max_results` | integer |  | 3-5 |

## launch_extended_search_task

Start an Advanced Research run.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `command` | string | ✅ |  |
| `output_markdown_artifact` | boolean |  |  |
| `output_react_artifact` | boolean |  |  |

## read_research_report

Read a finished research report.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `task_id` | string | ✅ |  |

## personal_finance_guide

Guidance on how to talk about the user's money. Reads no account data.

_No arguments._

## search_library_asset

Search ready-made explainer animations.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ |  |

## show_recommendation_cards

Recommend Claude apps or extensions.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `app_ids` | string (enum)[] | ✅ |  Values: `ios`, `android`, `claude_code_terminal`, `claude_code_vscode`, `claude_code_jetbrains`, `excel`, `powerpoint`, `word`, `outlook`, `chrome`, `claude_duet`. |
| `descriptions` | object |  |  |

## us_election_info

US voting rules, dates and live results.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `state` | string |  |  |
| `zip_code` | string |  |  |
| `question_about` | string (enum)[] |  | Topic names, such as voterId, voteEarly, dates |
| `language` | string (enum) |  |  Values: `en`, `es`. |
| `other_election_topic` | boolean |  |  |
| `also_asks_more` | boolean |  |  |
| `shows_results_card` | boolean |  |  |
| `results` | object |  |  |
| `results.kind` | string (enum) | ✅ |  Values: `race`, `chamber`. |
| `results.year` | integer | ✅ |  |
| `results.office` | string (enum) |  |  Values: `us_senate`, `us_house`, `governor`, `ballot_measure`, `other`. |
| `results.state` | string |  |  |
| `results.district` | integer |  |  |
| `results.chamber` | string (enum) |  |  Values: `us_house`, `us_senate`. |
| `results.election` | string (enum) |  |  Values: `general`, `runoff`, `special`. |
| `results.race_name` | string |  |  |

## propose_setting_change

Propose a new value for the preferred browser or the saved instructions. Nothing changes until the user presses Apply.

Load first: `ToolSearch({ query: "select:mcp__claude_ai__propose_setting_change" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `setting` | string (enum) | ✅ |  Values: `preferred_browser`, `instructions`. |
| `value` | string | ✅ |  |
| `old_text` | string |  | For instructions: exact passage to replace |
