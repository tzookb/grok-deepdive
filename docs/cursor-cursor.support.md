# `cursor.support` (cursor)

Built in: Cursor help: usage, feedback and finding things in the app.

- CheckSubscriptionUsage: Report the user's Grok Bot plan, usage, reset time, and which bots, routines, or days used the most.
- SendFeedback: Send the user's product feedback to the SpaceXAI team when they ask. Ask whether they want a reply unless they already said.

**2 tools**

| Tool | Summary |
|---|---|
| [`CheckSubscriptionUsage`](#checksubscriptionusage) | Report the user's Grok Bot subscription plan and usage. |
| [`SendFeedback`](#sendfeedback) | Send product feedback to the SpaceXAI team on the user's behalf, only when the user explicitly asks to file, send, or pass along feedback about Grok Bot. |

## CheckSubscriptionUsage

Report the user's Grok Bot subscription plan and usage. With no arguments it gives their plan, where their Grok Bot usage comes from now (their weekly usage limit, a trial, or their team's Enterprise usage), how much of it is used, their on-demand usage, and when it resets or the trial ends. Pass `breakdown` to group by up to two of bot, activity, routine, or day and show which bots, activities, routines, or days used it, as shares of all Grok Bot usage in the period. bot and routine take names as the user calls them and narrow the report to that bot or routine; activity narrows it to one kind of activity. period is this_week (the default), last_7_days, last_30_days, or this_billing_cycle, which covers an Enterprise team's current billing cycle so far and gives other plans the last 30 days instead; it can't pick an exact earlier week or billing cycle, or go back further than the last 30 days or the current billing cycle, and an earlier period shows only shares, never how much of that week's limit was used. limit caps how many bots or routines are listed. Call this when the user asks about their subscription, plan, usage, limits, on-demand usage, spend limit, when their usage resets, or which bots, routines, or days used the most. Read the Cursor-managed `usage-review` skill before you answer from this report, and follow it. Included usage covers Grok Bot only unless the report says the weekly usage limit is shared with the other apps on their plan. An on-demand amount covers Grok Bot and Cursor together. It can't see Cursor usage on its own, including Cloud Agents, so for that point the user to https://cursor.com/dashboard?tab=usage. Once included usage and credits run out and on-demand usage is off or at its spend limit, Grok Bot can't reply, run routines, or start work on its computer, wherever that computer runs, until usage resets or more is added. Never blame how long a chat is or suggest starting a new chat or conversation. Answer in the report's own words. Never name this tool, its options, or a skill to the user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `breakdown` | string (enum)[] |  | Up to two of bot, activity, routine, or day to group by, outermost first. _(minItems=1, maxItems=2)_ |
| `bot` | string |  | A bot name as the user calls it. _(minLength=1)_ |
| `routine` | string |  | A routine name as the user calls it. _(minLength=1)_ |
| `activity` | string (enum) |  | Only this kind of activity. Values: `chats`, `routines`, `bot`, `group_chats`. |
| `period` | string (enum) |  | The window the shares cover. Default this_week. this_billing_cycle is an Enterprise team's current billing cycle. The percent used, on-demand, and reset are always current. Values: `this_week`, `last_7_days`, `last_30_days`, `this_billing_cycle`. |
| `limit` | integer |  | Most bots or routines listed per level; the rest are summed. Default 5. _(minimum=1, maximum=20)_ |

## SendFeedback

Send product feedback to the SpaceXAI team on the user's behalf, only when the user explicitly asks to file, send, or pass along feedback about Grok Bot. Summarize their feedback faithfully in their own words; never invent feedback and never send it unprompted. Never include code, credentials, file contents, or connector content unless the user dictated it as part of their feedback. The user reviews the exact message on an approval card. The message is sent only if they approve. Feedback is read but never gets a support reply, so do not ask whether the user wants one or promise one. If the user needs support, tell them to email support@x.ai. If rate-limited, tell the user when to retry rather than retrying yourself.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `message` | string | ✅ | The user's feedback, in their own words. _(minLength=1, maxLength=4000)_ |
