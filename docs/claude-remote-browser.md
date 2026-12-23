# `remote-browser` (claude)

A cloud Chrome that runs on Anthropic's servers.

**22 tools**

| Tool | Summary |
|---|---|
| [`browser_batch`](#browser_batch) | Run up to 25 browser actions in one round trip. |
| [`browser_click`](#browser_click) | Click an element. |
| [`browser_close_file_chooser`](#browser_close_file_chooser) | Close an open file chooser without a file. |
| [`browser_drag`](#browser_drag) | Drag one element onto another. |
| [`browser_fill_form`](#browser_fill_form) | Fill several fields. |
| [`browser_form_request`](#browser_form_request) | Ask the user to enter a sign-in on a secure card. |
| [`browser_form_status`](#browser_form_status) | Read the state of a sign-in card. |
| [`browser_handle_dialog`](#browser_handle_dialog) | Accept or dismiss a page dialog. |
| [`browser_hover`](#browser_hover) | Hover over an element. |
| [`browser_navigate`](#browser_navigate) | Open a URL. |
| [`browser_navigate_back`](#browser_navigate_back) | Go back one page. |
| [`browser_press_and_hold`](#browser_press_and_hold) | Hold the mouse button on an element. |
| [`browser_press_key`](#browser_press_key) | Press a key. |
| [`browser_resize`](#browser_resize) | Resize the window. |
| [`browser_select_option`](#browser_select_option) | Pick from a dropdown. |
| [`browser_snapshot`](#browser_snapshot) | Accessibility snapshot of the page. |
| [`browser_solve_captcha`](#browser_solve_captcha) | Ask the user whether a CAPTCHA may be tried. |
| [`browser_tabs`](#browser_tabs) | List, open, close or select tabs. |
| [`browser_take_screenshot`](#browser_take_screenshot) | Screenshot the page, an element or a region. |
| [`browser_type`](#browser_type) | Type into an element. |
| [`browser_wait_for`](#browser_wait_for) | Wait for text or time. |
| [`browser_drag_to_offset`](#browser_drag_to_offset) | Press on an element, move the pointer by dx and dy CSS pixels from its centre (right and down positive) in small steps, and release: for puzzle sliders and kno… |

## browser_batch

Run up to 25 browser actions in one round trip.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `actions` | object[] | ✅ |  |
| `actions[].name` | string | ✅ |  |
| `actions[].input` | object | ✅ |  |

## browser_click

Click an element.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ | Snapshot ref plus a description |
| `button` | string (enum) |  |  Values: `left`, `right`, `middle`. |
| `doubleClick` | boolean |  |  |
| `modifiers` | string (enum)[] |  |  Values: `Alt`, `Control`, `ControlOrMeta`, `Meta`, `Shift`. |
| `action_summary` | string |  |  |

## browser_close_file_chooser

Close an open file chooser without a file.

_No arguments._

## browser_drag

Drag one element onto another.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `from` | string | ✅ |  |
| `to` | string | ✅ |  |
| `action_summary` | string |  |  |

## browser_fill_form

Fill several fields. Never passwords.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `fields` | object[] | ✅ |  |
| `fields[].target` | string | ✅ |  |
| `fields[].value` | string | ✅ |  |
| `fields[].type` | string (enum) |  |  Values: `textbox`, `checkbox`, `radio`, `combobox`, `slider`. |
| `action_summary` | string |  |  |

## browser_form_request

Ask the user to enter a sign-in on a secure card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `tab_url` | string | ✅ |  |
| `fields` | object[] |  |  |
| `with_username` | boolean |  |  |
| `first_step` | boolean |  |  |
| `named_user` | string |  |  |
| `with_code` | boolean |  |  |
| `found_code` | string |  |  |
| `found_in` | string (enum) |  |  Values: `mail`, `message`, `doc`, `user`. |
| `found_with` | string |  |  |

## browser_form_status

Read the state of a sign-in card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `request_id` | string |  |  |
| `password_accepted` | boolean |  |  |

## browser_handle_dialog

Accept or dismiss a page dialog.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `accept` | boolean | ✅ |  |
| `promptText` | string |  |  |
| `action_summary` | string |  |  |

## browser_hover

Hover over an element.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ |  |

## browser_navigate

Open a URL.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `url` | string | ✅ |  |

## browser_navigate_back

Go back one page.

_No arguments._

## browser_press_and_hold

Hold the mouse button on an element.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ |  |
| `seconds` | number | ✅ | Max 10 |
| `action_summary` | string |  |  |

## browser_press_key

Press a key.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `key` | string | ✅ |  |
| `seconds` | number |  |  |
| `action_summary` | string |  |  |

## browser_resize

Resize the window.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `width` | number | ✅ | 500-1920 |
| `height` | number | ✅ | 600-992 |

## browser_select_option

Pick from a dropdown.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ |  |
| `values` | string[] | ✅ |  |
| `action_summary` | string |  |  |

## browser_snapshot

Accessibility snapshot of the page.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ref` | string |  |  |
| `depth` | integer |  |  |
| `filter` | string (enum) |  |  Values: `interactive`. |
| `find` | string |  |  |
| `offset` | integer |  |  |
| `max_chars` | integer |  |  |

## browser_solve_captcha

Ask the user whether a CAPTCHA may be tried. Solves nothing itself.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `site` | string | ✅ |  |

## browser_tabs

List, open, close or select tabs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `list`, `new`, `close`, `select`. |
| `index` | number |  |  |

## browser_take_screenshot

Screenshot the page, an element or a region.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string |  |  |
| `fullPage` | boolean |  |  |
| `region` | number[] |  |  |
| `scale` | number |  |  |
| `type` | string (enum) |  |  Values: `png`, `jpeg`. |
| `save` | boolean |  |  |

## browser_type

Type into an element. Never passwords.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `target` | string | ✅ |  |
| `text` | string | ✅ |  |
| `slowly` | boolean |  |  |
| `submit` | boolean |  |  |
| `action_summary` | string |  |  |

## browser_wait_for

Wait for text or time.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `text` | string |  |  |
| `textGone` | string |  |  |
| `time` | number |  |  |

## browser_drag_to_offset

Press on an element, move the pointer by dx and dy CSS pixels from its centre (right and down positive) in small steps, and release: for puzzle sliders and knobs that must be dragged a distance rather than dropped onto another element. Widgets that verify on release, such as slider puzzles, judge where the pointer is let go, so on those every call is an attempt: measure the distance first, never a trial drag. The element is scrolled into view first and the release point is kept inside the viewport; nothing else of a click applies.

Load first: `ToolSearch({ query: "select:mcp__remote-browser__browser_drag_to_offset" })`

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action_summary` | string |  | A few words saying what this action does and to what, for example 'Sends the drafted reply to pat@example.com' or 'Opens the Filters menu'. Set it on every call. State the effect only, and accurately: no reasons, nothing about what you were asked or allowed to do, no passwords or other secrets. One line of plain text, at most 200 characters, with no name=value pair. |
| `dx` | number | ✅ | CSS pixels to move the pointer right before releasing (negative: left; at most 2000 either way) |
| `dy` | number | ✅ | CSS pixels to move the pointer down before releasing (negative: up; at most 2000 either way) |
| `target` | string | ✅ | Exact element ref from the page snapshot, a space, then a human-readable description of it, used to obtain permission: "e8 Slider knob" |
