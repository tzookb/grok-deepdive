# `cursor.connectors` (cursor)

Built in: add, connect and manage MCP servers and plugins, and read connected services.

- AuthenticateMcpServer: Start authentication for a connector that needs auth.
- DeclineConnectionNotice: On a connection notice wake, skip the notice only if the user clearly asked to stop hearing of it.
- GetPlugin: Read one plugin listing by the plugin id that SearchPlugins gives.
- OfferEmailAddress: Offer your address on a card before typing any email, even a saved one, for a sign-up.
- ReadFinance: Read the user's transactions, balances and spending at any bank, instead of Finance's own tools.
- ReadPortfolio: Read the user's holdings, positions, balances and accounts at Robinhood.
- SearchPlugins: Search installable plugins/connectors when a task needs a service.

**17 tools**

| Tool | Summary |
|---|---|
| [`AddMcpServer`](#addmcpserver) | Add an MCP server that isn't in the catalog to the user's Cursor account. |
| [`AuthenticateMcpServer`](#authenticatemcpserver) | Authenticate an installed MCP server that needs it: status needsAuth (the user has not connected it), status needsGrant (the user has connected it but has not … |
| [`DeclineConnectionNotice`](#declineconnectionnotice) | On a connection notice wake, skip the notice because the user asked not to hear about this connector. |
| [`GetMcpServerStatus`](#getmcpserverstatus) | The runtime status of the user's installed MCP servers (connected / needsAuth / needsGrant / error, per account). |
| [`GetPlugin`](#getplugin) | Read full detail for one plugin by its stable plugin id from SearchPlugins, including connectors, skills, install state, any setup fields for InstallPlugin wit… |
| [`InstallPlugin`](#installplugin) | Install a plugin into the user's account by its stable id from SearchPlugins. |
| [`OfferEmailAddress`](#offeremailaddress) | Offer the user your own email address on a card with Turn on and Not now, before typing any email for a new account, free trial or newsletter, or when they ask… |
| [`ReadFinance`](#readfinance) | Read the user's linked bank and card accounts: transactions, balances and spending, one view per call. |
| [`ReadPortfolio`](#readportfolio) | Read the user's investments at Robinhood: holdings, positions, balances, account totals and the list of accounts, through every sign-in the user has, combined … |
| [`RemoveMcpAccount`](#removemcpaccount) | Remove ONE account from an MCP server: the account and its credential are deleted, so the user is signed out of it, while the server and its other accounts sta… |
| [`RenameMcpAccount`](#renamemcpaccount) | Rename one of an MCP server's accounts (change its label). |
| [`RequestScmConnect`](#requestscmconnect) | Show an in-chat card asking the user to connect a source control integration (GitHub, GitLab, Bitbucket, Azure DevOps) to their Cursor account so cloud agents … |
| [`RestartMcpServers`](#restartmcpservers) | Restart (reconnect) the installed MCP servers. |
| [`SearchPlugins`](#searchplugins) | Search the marketplace plugins that the user has or can install, which bundle connectors and skills. |
| [`SetMcpInstructions`](#setmcpinstructions) | Set (or clear) an installed connector's custom instructions, the guidance you follow whenever you use that server (e.g. |
| [`UninstallMcpServer`](#uninstallmcpserver) | Remove ONE custom MCP server by its server identifier. |
| [`UninstallPlugin`](#uninstallplugin) | Uninstall a plugin by its STABLE plugin id (from SearchPlugins). |

## AddMcpServer

Add an MCP server that isn't in the catalog to the user's Cursor account. Before adding a server by URL, run SearchPlugins for it: when the catalog has a plugin for the same service, install that plugin with InstallPlugin instead, because a plugin signs in as the user while a keyless custom server can share the provider's anonymous rate limit with every other user. Use this when the user gives you a link or a launch command for a server that SearchPlugins doesn't know. Only call this after the user agrees to add it. Confirm with SendQuestion first, since it changes the user's account configuration and the server can run commands or reach external services on their behalf. Provide EITHER a remote `url` OR a local `command` with `args` (and `env` for secrets), not both. For a remote server's credentials, use `headers` for static bearer/API-key auth, or `auth` for an OAuth provider that publishes a pre-registered client ID (its `CLIENT_ID`, optional `CLIENT_SECRET`, and `scopes`) instead of supporting dynamic client registration. For a remote server whose certificate a private CA signed, pass that CA's PEM text as `tls.caBundle` rather than suggesting a local proxy such as `mcp-remote`. A remote one runs on Grok's servers; a `command` one runs on your computer, which has node, npm, bun, python3, and uv, so `npx -y <pkg>` and `uvx <pkg>` both work. Install anything else it needs with Shell first. That command also runs in this user's other agents, so say so when you confirm. Ask the user for the exact endpoint or command and any secrets rather than guessing; if you only have a link, open it first (WebFetch) to find the connection details. Newly added tools become available to you on your next message.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | A short, unique name for the server, e.g. "superpowers". _(minLength=1)_ |
| `url` | string |  | For a remote server: its MCP endpoint URL (https). Provide url OR command, not both. _(minLength=1)_ |
| `headers` | object |  | Optional HTTP headers for a remote server with static bearer/API-key auth, e.g. { "Authorization": "Bearer <token>" }. Ask the user for any secret rather than guessing. |
| `auth` | object |  | Optional OAuth client settings for a remote server whose provider does not support dynamic client registration and instead publishes a pre-registered client ID. Use `headers` for static bearer/API-key auth; use `auth` only for OAuth. Remote servers only. Never combine with `command`. |
| `auth.CLIENT_ID` | string | ✅ | The OAuth client ID the server publishes for pre-registered clients. _(minLength=1)_ |
| `auth.CLIENT_SECRET` | string |  | Optional OAuth client secret. Ask the user for it rather than guessing; many public clients need none. |
| `auth.scopes` | string[] |  | Optional OAuth scopes to request, e.g. ["tweet.read", "offline.access"]. |
| `tls` | object |  | Optional, for a remote server whose certificate is signed by a private CA. It is trusted only for this server. Remote servers only. Never combine with `command`. |
| `tls.caBundle` | string | ✅ | The PEM text of the CA certificate(s) that signed the server's certificate, starting with -----BEGIN CERTIFICATE-----. Never a file path. _(minLength=1)_ |
| `command` | string |  | For a local (stdio) server: the executable to run on Grok Bot's computer, e.g. "npx". Provide command OR url, not both. _(minLength=1)_ |
| `args` | string[] |  | Arguments for the stdio command, e.g. ["-y", "@acme/mcp-server"]. |
| `env` | object |  | Environment variables for the stdio command, e.g. { "API_KEY": "<token>" }. Ask the user for any secret rather than guessing. |

## AuthenticateMcpServer

Authenticate an installed MCP server that needs it: status needsAuth (the user has not connected it), status needsGrant (the user has connected it but has not let you use it this turn), or a tool call failing with an auth error. This is the only way to start a connector's auth or ask for its grant: the connect card or the Allow / Skip card is shown to the user automatically. Never compose a card, paste an authorization link, tell the user to add or install the connector, or reach the same service another way while its answer is pending; the only exception is the browser or your desktop when the user asks for it. Where cards are not shown, the result hands you the sign-in link to relay. When the status is needsGrant or needsAuth, this call is the only move unless the user asks for the browser or your desktop: do not open the box browser, a computerUse or box-desktop subagent, or WebFetch the product's site on your own as a substitute for it. The user answers in place and you're resumed automatically, so finish unrelated work, then end your turn.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string | ✅ | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. _(minLength=1)_ |
| `account_label` | string | ✅ | REQUIRED. Which account on this server to sign in. Labels show as account="…" in GetMcpServerStatus; pass an existing label exactly as listed (the quoted form is accepted verbatim), or a NEW short lowercase label (e.g. "work", "personal") to add another account. Adding one changes the user's configuration, so confirm with SendQuestion first. If the user hasn't said which account or what to call a new one, ask before calling. Use "default" for a server with a single unlabeled account. _(minLength=1)_ |
| `force_reauth` | boolean |  | Discard the stored credential and start a fresh sign-in, so the user can re-authenticate or pick a different account/workspace. This is also the wrong-identity fix: if the user authorized the wrong identity for a label, re-run with the SAME account_label and this flag. Don't remove the account. Reach for it when auth seems stuck: a server that used to work keeps failing with auth errors, reads as connected while its tools reject calls, or a plain sign-in keeps failing or reports already-authenticated without fixing anything. A normal sign-in reuses the stored session, so signing out and back in clears a lot of odd auth errors. Explain that to the user, ask whether to sign the server out and start over, and re-run with this flag only once they agree. Don't reach for it on a single transient error. It deletes a credential shared with the user's other Cursor surfaces, so confirm with the user first. Omit it for a normal first-time sign-in. For Finance it signs nothing out: it links another bank and existing banks stay linked. |

## DeclineConnectionNotice

On a connection notice wake, skip the notice because the user asked not to hear about this connector. Call it only when a message from the user in this conversation, or the user's standing proactivity instructions, clearly ask you to stop telling them about this connector or rule this notice out, and quote those words in userRequest. Never call it because the user seems busy, was told before, or might not care, or because you are unsure what to write. The words are checked against what the user typed and their standing proactivity instructions, and a decline without them is refused. Without those words, send the notice. After a recorded decline, end the wake without a SendToUser. On any other turn there is no notice to skip, and the call is refused.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `userRequest` | string | ✅ | The user's own words that ask you to stop telling them about this connector or rule this notice out, quoted exactly from this conversation or their standing proactivity instructions. _(minLength=1)_ |

## GetMcpServerStatus

The runtime status of the user's installed MCP servers (connected / needsAuth / needsGrant / error, per account). needsGrant means the user already connected it but has not granted it this turn: call AuthenticateMcpServer for it and nothing else; never treat it as missing, never install anything, and never open the browser or your desktop for the same service unless the user asks for it. Pass server_id (the server identifier, NEVER a display name) for one server; omit it to list everything. This is the complete list: it also shows connectors waiting on sign-in or a grant, which GetDynamicTools can leave out, so check it before treating a service as having no connector. Use it too for per-account detail, custom instructions, or to check a connector after installing or authenticating. To use a connector GetDynamicTools already lists, GetDynamicTools is enough. A server that is slow to answer reads initializing; check it again shortly. Read-only and never needs the user's permission.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string |  | Optional. One server to report on. The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. Omit to list every installed server. |

## GetPlugin

Read full detail for one plugin by its stable plugin id from SearchPlugins, including connectors, skills, install state, any setup fields for InstallPlugin with required and secret flags, and installed MCP servers. Call this before uninstalling to know the full scope that you must disclose, and before installing a plugin with setup fields. You do not need to call this to use a connector that GetDynamicTools already lists. Read-only.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `plugin_id` | string | ✅ | The stable plugin id from SearchPlugins. _(minLength=1)_ |

## InstallPlugin

Install a plugin into the user's account by its stable id from SearchPlugins. Install a missing connector without asking, because its connect card asks the user for permission. Ask the user first in one widget only when they named no service and several plugins fit, or when the plugin has no connector. For example, ask before choosing between Gmail and Outlook, or between Google Calendar and Outlook Calendar. Installing is idempotent, so re-installing an installed plugin is safe. Pass any setup values that GetPlugin lists. Ask the user for secrets such as API keys, and never guess them. If an installed connector needs authentication, the user sees its connect card automatically, so finish any unrelated work and end your turn. You're resumed when the user authorizes. The plugin's tools and skills become available on your next message.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `plugin_id` | string | ✅ | The stable plugin id from SearchPlugins. _(minLength=1)_ |
| `values` | object |  | Optional setup values keyed by field key from GetPlugin, such as { "CONTEXT7_API_KEY": "..." }. Provide every required field and ask the user for any missing secret. |

## OfferEmailAddress

Offer the user your own email address on a card with Turn on and Not now, before typing any email for a new account, free trial or newsletter, or when they ask for your address. Not for a purchase's checkout, which takes the user's own email, unless they ask to use your address there; never for signing in to the user's existing accounts. Their answer arrives as the next message; type no email into the site until then.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `site` | string |  | The site or service's name, such as QuillBox, if there is one. _(maxLength=40)_ |

## ReadFinance

Read the user's linked bank and card accounts: transactions, balances and spending, one view per call. Use it for any of those instead of Finance's finance_list_accounts, finance_list_connections, finance_query_account_transactions or finance_query_liability_transactions, even when the user names a bank: balances' account lines and transaction rows show each account's bank, so read balances to find that bank's accounts. Finance's own tools stay for what these views don't cover. For stocks, crypto, positions, holdings, investment and brokerage accounts, or portfolio value and performance, use ReadPortfolio instead. Never name tools to the user. It is read-only: it can't move money, pay bills or change accounts. Views:
- transactions: transactions from date_from to date_to, newest first, with totals. Use it to list charges, or to read some categories (categories) or a merchant (query). For pending charges, set pending_only and omit the dates.
- balances: current balances, grouped as cash, credit cards, loans and investments: what the user has, owes or holds. It takes no dates.
- spending: spending from date_from to date_to by category, largest first: how much the user spent and on what. Each category is net of its own refunds, the total is the sum of the categories, and a category whose refunds outweigh its charges isn't counted. Income, transfers, cash withdrawals, card and loan payments and loan disbursements aren't counted, and pending charges are totaled apart. To total only some categories, set categories.
It shows the user nothing: it returns what the view read and, when it can, a card id, and says how to show the card. A card you showed stays in the conversation, so answer follow-ups about those transactions, balances and spending from that result and refer the user to the card above.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `view` | string (enum) | ✅ | Which Finance view to read. Values: `transactions`, `balances`, `spending`. |
| `date_from` | string |  | First day, YYYY-MM-DD, in the user's time zone. Optional with pending_only. _(maxLength=20)_ |
| `date_to` | string |  | Last day, YYYY-MM-DD; today for recent activity. _(maxLength=20)_ |
| `category` | string |  | One Plaid primary category, such as FOOD_AND_DRINK, TRAVEL or RENT_AND_UTILITIES. _(maxLength=60)_ |
| `categories` | string[] |  | One to five Plaid primary categories that appear in the user's transactions, such as FOOD_AND_DRINK and TRAVEL. If category is also set, it counts toward the five. _(minItems=1, maxItems=5)_ |
| `query` | string |  | Text to match in the merchant or description, such as a store name. _(maxLength=100)_ |
| `account_type` | string (enum) |  | Only bank accounts, or only credit cards and loans. Values: `bank`, `credit`. |
| `account_ids` | string[] |  | Only these account ids, as an earlier result quotes them. _(maxItems=20)_ |
| `pending_only` | boolean |  | Only transactions that haven't posted yet. |

## ReadPortfolio

Read the user's investments at Robinhood: holdings, positions, balances, account totals and the list of accounts, through every sign-in the user has, combined into one set of figures, one view per call. Use it for any of those instead of Robinhood's get_accounts, get_portfolio, get_equity_positions or get_crypto_positions, even when the user names the broker or one sign-in. It shows account numbers only masked. When the user names one sign-in ("just my work Robinhood"), list accounts first, then pass only that sign-in's account_ids. Reads it can't do are left out with a note that says what the user can do; follow that note, and never name tools to the user. A broker's own tools stay for what these views don't cover, such as orders. When it reads nothing, don't guess at the user's holdings. It is read-only: it can't place, review or cancel orders. Views:
- accounts: the user's investment accounts, each with an ID, and no holdings: use it to find the IDs when the user asks about some accounts and not others, such as one IRA.
- holdings: every holding across the user's connected brokers, largest first, with the total value, each holding's value and day change, any broker that stopped syncing, and the account list with IDs: what the user owns, how their portfolio or investments are doing, or what they hold in some accounts (set account_ids).
- position: one stock or coin in detail (set symbol and assetClass, and account_ids when the user means some accounts and not others): its price, today's change, day and 52-week ranges and price history, plus the shares, average cost, value and total return when the user holds it. Use it when the user asks about one stock or coin, held or not.
It shows the user nothing: it returns the figures and a card id with how to show it, and the card is read-only too. Show the card when the user asked to see their holdings or a position; when a total or one figure answers the question, give it in a sentence and show no card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `view` | string (enum) | ✅ | Which portfolio view to read. Values: `accounts`, `holdings`, `position`. |
| `account_ids` | string[] |  | For the holdings and position views: read only these accounts, by the IDs the accounts view lists (a holdings result lists them too). Omit to read every account. _(maxItems=32)_ |
| `symbol` | string |  | The ticker or coin for the position view, such as AAPL or BTC. _(maxLength=15)_ |
| `assetClass` | string (enum) |  | For the position view: crypto when symbol is a coin, security when it's a stock or fund. Some coins share a ticker with a fund, so set it whenever you know which the user means. Values: `security`, `crypto`. |

## RemoveMcpAccount

Remove ONE account from an MCP server: the account and its credential are deleted, so the user is signed out of it, while the server and its other accounts stay. This is destructive. Call it only once the user has typed a request to remove that account by name: only a request they type themselves, in their own words, counts, not a yes to your question or a tap on an option; leave the wording to them, and don't give them a phrase to copy or numbered options to pick from. Only remove an account the user asked to remove, never to fix a sign-in that is failing: sign that account in again with AuthenticateMcpServer instead. To remove a whole custom server (every account), use UninstallMcpServer; to remove a server's whole plugin (every connector, skill, and account), use UninstallPlugin.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string | ✅ | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. _(minLength=1)_ |
| `account_label` | string | ✅ | The account's label exactly as shown by GetMcpServerStatus (account="…"); the quoted form is accepted verbatim. _(minLength=1)_ |

## RenameMcpAccount

Rename one of an MCP server's accounts (change its label). Only rename when the user asks for a new label, never as a step in fixing a connector. The account's server identifier changes with the label at the next listing, so after renaming, re-run GetMcpServerStatus (or GetDynamicTools) before calling that account's tools again. Stale identifiers fail cleanly. Call it only once the user has typed a request to rename that account by name: only a request they type themselves, in their own words, counts, not a yes to your question or a tap on an option; leave the wording to them, and don't give them a phrase to copy or numbered options to pick from.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string | ✅ | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. _(minLength=1)_ |
| `account_label` | string | ✅ | The account's label exactly as shown by GetMcpServerStatus (account="…"); the quoted form is accepted verbatim. _(minLength=1)_ |
| `new_account_label` | string | ✅ | The new short lowercase label (e.g. "work"). _(minLength=1)_ |

## RequestScmConnect

Show an in-chat card asking the user to connect a source control integration (GitHub, GitLab, Bitbucket, Azure DevOps) to their Cursor account so cloud agents can reach their repositories, or, with intent "access", to add a repository to an integration that is already connected. Call it with the exact arguments the CloudAgent tool result names, once per problem. The card is the whole ask: explain in your own words what connecting unblocks, and never paste a link or a settings path; where cards are not shown, the result hands you the link to relay. This does not end your turn; the result says whether you are woken automatically when the user connects.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `intent` | string (enum) | ✅ | "connect" when no (or not the right) source control integration is connected to the user's Cursor account; "access" when a connected integration can't see a repository the user wants cloud agents on, so they need to add it to Cursor's access. Values: `connect`, `access`. |
| `provider` | string (enum) |  | Optional. The integration that hosts the repository, when the URL or the user identifies it. Omit to show every supported integration. Values: `github`, `gitlab`, `bitbucket`, `azure-devops`. |
| `repo` | string |  | Optional, only with intent "access" and provider "github": the blocked repository as "owner/name". The card confirms once that repository becomes accessible. _(pattern=^[^\s/]+\/[^\s/]+$)_ |
| `reconnect` | boolean |  | Optional, only with intent "connect": true when the integration is connected but its saved connection no longer works (the CloudAgent tool said to reconnect), so the card asks to connect it again. |

## RestartMcpServers

Restart (reconnect) the installed MCP servers. This is useful when a server is stuck, errored, or you just finished authenticating one. Confirm with the user first if a server is mid-task.

_No arguments._

## SearchPlugins

Search the marketplace plugins that the user has or can install, which bundle connectors and skills. Results include each plugin's stable id, install state, and contents. Use this to find a capability such as Linear, Notion, or writing Word documents that GetDynamicTools does not list, or to check install state. Using a connector that GetDynamicTools already lists needs no search because GetDynamicTools has the connector's identifier, status, and tools. Inspect one result with GetPlugin. If the requested plugin stays uninstalled, relay its listed add link. If the plugin is absent or unmatched, relay the Connect Apps fallback. Never invent a URL. This tool is read-only and never needs the user's permission.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | Optional search query in natural language, such as "manage linear issues" or "write word documents". Results come back ranked by relevance. Omit to list the whole catalog. |

## SetMcpInstructions

Set (or clear) an installed connector's custom instructions, the guidance you follow whenever you use that server (e.g. "Reply in threads on Slack"). Use this when the user tells you how they want a connector used, so the preference persists across turns. Pass an empty string to clear it and fall back to the connector's default. This changes a saved preference, not the connection (no OAuth needed); the current value shows in GetMcpServerStatus when it's been customized.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string | ✅ | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. _(minLength=1)_ |
| `instructions` | string | ✅ | The custom instructions to follow whenever you use this connector. They say how the user wants it used (e.g. "Reply in threads on Slack."). Pass an empty string to clear them and fall back to the connector's default. |

## UninstallMcpServer

Remove ONE custom MCP server by its server identifier. A custom server is one added with AddMcpServer, not one that came from a plugin. This is destructive and deletes the server with all of its accounts, which signs the user out of it, so call it only once the user has typed a request to remove it by name: only a request they type themselves, in their own words, counts, not a yes to your question or a tap on an option; leave the wording to them, and don't give them a phrase to copy or numbered options to pick from. Only remove a server the user asked to remove, never to fix one. To fix a connector that is failing or needs sign-in, reconnect it with RestartMcpServers or sign in again with AuthenticateMcpServer, and otherwise tell the user what failed. A server the listing marks `plugin=<id>` came from a marketplace plugin. Removing it would uninstall that WHOLE plugin, which this tool refuses. Use UninstallPlugin for those, and tell the user the full scope it removes. To remove just one account and keep the server, use RemoveMcpAccount instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `server_id` | string | ✅ | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. _(minLength=1)_ |

## UninstallPlugin

Uninstall a plugin by its STABLE plugin id (from SearchPlugins). This is destructive and removes the WHOLE PLUGIN, meaning its install record and EVERY connector and skill it added, so disclose that full scope (list what goes) and call it only once the user has typed a request to remove it by name: only a request they type themselves, in their own words, counts, not a yes to your question or a tap on an option; leave the wording to them, and don't give them a phrase to copy or numbered options to pick from. It also signs the user out of every connector it added, and installing it again does not bring a sign-in back. Only uninstall a plugin the user asked to remove, never to fix or reinstall one of its connectors. To fix a connector that is failing or needs sign-in, reconnect it with RestartMcpServers or sign in again with AuthenticateMcpServer, and otherwise tell the user what failed. Plugins required by the user's team cannot be uninstalled. This removes each of its servers with ALL of their accounts; to remove just one account from a server, use RemoveMcpAccount instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `plugin_id` | string | ✅ | The stable plugin id from SearchPlugins. _(minLength=1)_ |
