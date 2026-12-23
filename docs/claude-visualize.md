# `visualize` (claude)

Inline SVG and HTML widgets in the chat.

**2 tools**

| Tool | Summary |
|---|---|
| [`read_me`](#read_me) | Returns required context for show_widget (CSS variables, colors, typography, layout rules, examples). |
| [`show_widget`](#show_widget) | Show visual content — SVG graphics, diagrams, charts, or interactive HTML widgets — that renders inline alongside your text response. |

## read_me

Returns required context for show_widget (CSS variables, colors, typography, layout rules, examples). Call before your first show_widget call. Call again later if you need a different module. Do NOT mention or narrate this call to the user — it is an internal setup step. Call it silently and proceed directly to the visualization in your response.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `modules` | string (enum)[] |  | Which module(s) to load. Pick all that fit. Values: `diagram`, `mockup`, `interactive`, `data_viz`, `art`, `chart`, `elicitation`. |
| `platform` | string (enum) |  | The client platform the widget will render on. Pass 'mobile' when your system prompt indicates a mobile client (narrow ~380px viewport) so SVG viewBox and layout guidance are sized accordingly; otherwise pass 'desktop'. Defaults to 'unknown' (desktop sizing). Values: `mobile`, `desktop`, `unknown`. |

## show_widget

Show visual content — SVG graphics, diagrams, charts, or interactive HTML widgets — that renders inline alongside your text response.
Use for flowcharts, architecture diagrams, dashboards, forms, calculators, data tables, games, illustrations, or any visual content.
The code is auto-detected: starts with <svg = SVG mode, otherwise HTML mode.
A global sendPrompt(text) function is available — it sends a message to chat as if the user typed it.
IMPORTANT: Call read_me before your first show_widget call. Do NOT narrate or mention the read_me call to the user — call it silently, then respond as if you went straight to building the visualization.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `title` | string | ✅ | Short snake_case identifier for this visual. Must be specific and disambiguating — if the conversation has multiple visuals, this title alone should tell you which one is being referenced (e.g. 'q4_revenue_by_product_line' not 'chart', 'oauth_login_flow' not 'diagram'). Also used as the download filename, so no spaces or special characters. |
| `widget_code` | string | ✅ | SVG or HTML code to render. For SVG: raw SVG code starting with <svg> tag, colors and sizes as read_me says. Example: <svg viewBox="0 0 W H" xmlns="http://www.w3.org/2000/svg">...</svg>. For HTML: raw HTML content to render, do NOT include DOCTYPE, <html>, <head>, or <body> tags. Use CSS variables for theming. Keep background transparent and avoid top-level side padding. Scripts are supported but execute after streaming completes. |
