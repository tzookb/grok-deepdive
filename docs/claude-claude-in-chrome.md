# `claude-in-chrome` (claude)

The user's own Chrome, through the browser extension.

**20 tools**

| Tool | Summary |
|---|---|
| [`browser_batch`](#browser_batch) | Run several browser actions in one round trip, in order, stopping on the first error. |
| [`browser_press_and_hold`](#browser_press_and_hold) | Hold the mouse button on an element. |
| [`computer`](#computer) | Mouse, keyboard and screenshots in the user's Chrome. |
| [`file_upload`](#file_upload) | Upload files straight to a file input. |
| [`find`](#find) | Find up to 20 elements by natural language. |
| [`form_input`](#form_input) | Set the value of a form element. |
| [`get_page_text`](#get_page_text) | Extract the page's raw text, article content first. |
| [`gif_creator`](#gif_creator) | Record browser actions and export them as an animated GIF. |
| [`javascript_tool`](#javascript_tool) | Run JavaScript in the page and return the last expression. |
| [`list_connected_browsers`](#list_connected_browsers) | List the Chrome instances connected to the account. |
| [`navigate`](#navigate) | Open a URL, or go back or forward. |
| [`read_console_messages`](#read_console_messages) | Read a tab's console messages. |
| [`read_network_requests`](#read_network_requests) | Read the HTTP requests a page has made. |
| [`read_page`](#read_page) | Accessibility tree of the page. |
| [`resize_window`](#resize_window) | Resize the browser window. |
| [`select_browser`](#select_browser) | Choose which connected Chrome to use. |
| [`tabs_close_mcp`](#tabs_close_mcp) | Close a tab in this session's tab group. |
| [`tabs_context_mcp`](#tabs_context_mcp) | List the tabs this session may use. |
| [`tabs_create_mcp`](#tabs_create_mcp) | Open a new empty tab in the session's group. |
| [`upload_image`](#upload_image) | Upload a recent screenshot to a file input or drop target. |

## browser_batch

Run several browser actions in one round trip, in order, stopping on the first error. One tab per batch.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__browser_batch" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `actions` | object[] | ✅ |  |
| `actions[].name` | string | ✅ | Tool name |
| `actions[].input` | object | ✅ | Same input as the standalone call |

## browser_press_and_hold

Hold the mouse button on an element.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__browser_press_and_hold" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ | Ref plus a description |
| `seconds` | number | ✅ | Max 10 |
| `tabId` | number | ✅ |  |
| `coordinate` | number[] |  | x and y, for a control with no ref |

## computer

Mouse, keyboard and screenshots in the user's Chrome.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__computer" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `left_click`, `right_click`, `type`, `screenshot`, `wait`, `scroll`, `key`, `left_click_drag`, `double_click`, `triple_click`, `zoom`, `scroll_to`, `hover`. |
| `tabId` | number | ✅ |  |
| `coordinate` | number[] |  | x and y |
| `start_coordinate` | number[] |  | Drag start |
| `ref` | string |  | Element ref, in place of coordinate |
| `text` | string |  | Text to type or keys to press |
| `modifiers` | string |  | ctrl, shift, alt, cmd |
| `scroll_direction` | string (enum) |  |  Values: `up`, `down`, `left`, `right`. |
| `scroll_amount` | number |  | 1-10, default 3 |
| `duration` | number |  | Seconds for wait, max 10 |
| `repeat` | number |  | Key repeats, 1-100 |
| `region` | number[] |  | x0, y0, x1, y1 for zoom |
| `scale` | number |  | 0.1-1 |
| `save_to_disk` | boolean |  |  |
| `action_summary` | string |  |  |

## file_upload

Upload files straight to a file input. At most 3.8 MB a call.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__file_upload" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `paths` | string[] | ✅ | Absolute paths |
| `ref` | string | ✅ | The file input's ref |
| `tabId` | number | ✅ |  |
| `origin` | string | ✅ | The page's origin, checked before upload |

## find

Find up to 20 elements by natural language.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__find" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ |  |
| `tabId` | number | ✅ |  |

## form_input

Set the value of a form element.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__form_input" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ref` | string | ✅ |  |
| `value` | string \| boolean \| number | ✅ |  |
| `tabId` | number | ✅ |  |
| `action_summary` | string |  |  |

## get_page_text

Extract the page's raw text, article content first.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__get_page_text" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tabId` | number | ✅ |  |

## gif_creator

Record browser actions and export them as an animated GIF.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__gif_creator" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `start_recording`, `stop_recording`, `export`, `clear`. |
| `tabId` | number | ✅ |  |
| `download` | boolean |  | For export |
| `filename` | string |  |  |
| `options` | object |  |  |
| `options.quality` | number |  | 1-30, lower is better |
| `options.showClickIndicators` | boolean |  |  |
| `options.showDragPaths` | boolean |  |  |
| `options.showActionLabels` | boolean |  |  |
| `options.showProgressBar` | boolean |  |  |
| `options.showWatermark` | boolean |  |  |

## javascript_tool

Run JavaScript in the page and return the last expression.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__javascript_tool" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string | ✅ | Must be javascript_exec |
| `text` | string | ✅ | Code. Top-level await works |
| `tabId` | number | ✅ |  |

## list_connected_browsers

List the Chrome instances connected to the account.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__list_connected_browsers" })`

_No arguments._

## navigate

Open a URL, or go back or forward.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__navigate" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `url` | string | ✅ | URL, back or forward |
| `tabId` | number |  | Optional for a standalone URL call |

## read_console_messages

Read a tab's console messages.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__read_console_messages" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tabId` | number | ✅ |  |
| `pattern` | string |  | Regex filter |
| `onlyErrors` | boolean |  |  |
| `limit` | number |  | Default 100 |
| `clear` | boolean |  |  |

## read_network_requests

Read the HTTP requests a page has made.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__read_network_requests" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tabId` | number | ✅ |  |
| `urlPattern` | string |  | Substring filter |
| `limit` | number |  | Default 100 |
| `clear` | boolean |  |  |

## read_page

Accessibility tree of the page.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__read_page" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tabId` | number | ✅ |  |
| `filter` | string (enum) |  |  Values: `interactive`, `all`. |
| `depth` | number |  | Default 15 |
| `ref_id` | string |  | Read only this element's subtree |
| `max_chars` | number |  | Default 50000 |

## resize_window

Resize the browser window.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__resize_window" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `width` | number | ✅ |  |
| `height` | number | ✅ |  |
| `tabId` | number | ✅ |  |

## select_browser

Choose which connected Chrome to use.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__select_browser" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `deviceId` | string | ✅ |  |

## tabs_close_mcp

Close a tab in this session's tab group.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__tabs_close_mcp" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tabId` | integer | ✅ |  |

## tabs_context_mcp

List the tabs this session may use. Called before other browser tools.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__tabs_context_mcp" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `createIfEmpty` | boolean |  |  |

## tabs_create_mcp

Open a new empty tab in the session's group.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__tabs_create_mcp" })`

_No arguments._

## upload_image

Upload a recent screenshot to a file input or drop target.

Load first: `ToolSearch({ query: "select:mcp__claude-in-chrome__upload_image" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `imageId` | string | ✅ | Screenshot id |
| `tabId` | number | ✅ |  |
| `ref` | string |  | File input, or use coordinate |
| `coordinate` | number[] |  | Drop target |
| `filename` | string |  | Default image.png |
