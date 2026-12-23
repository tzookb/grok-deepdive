# `visualize` (claude)

Inline SVG and HTML widgets in the chat.

**2 tools**

| Tool | Summary |
|---|---|
| [`read_me`](#read_me) | Load design rules before the first widget. |
| [`show_widget`](#show_widget) | Render SVG or HTML inline. |

## read_me

Load design rules before the first widget.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `modules` | string (enum)[] |  |  Values: `diagram`, `mockup`, `interactive`, `data_viz`, `art`, `chart`, `elicitation`. |
| `platform` | string (enum) |  |  Values: `mobile`, `desktop`, `unknown`. |

## show_widget

Render SVG or HTML inline.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `title` | string | ✅ |  |
| `widget_code` | string | ✅ |  |
