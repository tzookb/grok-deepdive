# `cursor.team` (cursor)

Built in: manage this bot, its team and where it lives.

- DisconnectChannel: Disconnect one of your connected channels.
- JoinProject: Join a teammate's Grok Build Project from a share link, agent link, or bc id.
- ListSections: List the user's sidebar sections and their ids, to place a new agent with CreateAgent.
- ProposeRuleChange: Propose a change to the user's own Auto-review rules on a card they confirm.
- SearchBotTemplates: Find Bot templates to link when the user wants a new Bot for a job.
- SearchTeamBots: Find shared Bots when a request may be another bot's job; never mention looking for bots.
- ShareProject: Get the link to one of the user's Grok Build Projects so they can share it.

**13 tools**

| Tool | Summary |
|---|---|
| [`CreateAgent`](#createagent) | Create a new agent (a new teammate assistant) for your user, with a name, an optional persona/description, and an optional sidebar section id from ListSections. |
| [`CreateBotShareJson`](#createbotsharejson) | Stage a draft version of this bot from the reusable recipe. |
| [`CreateChannel`](#createchannel) | Create a channel, a named group chat of one or more of your user's agents, and get its id back. |
| [`DisconnectChannel`](#disconnectchannel) | Disconnect one of your channels; the live connection closes within seconds. |
| [`JoinProject`](#joinproject) | Join a Grok Build Project as the user and create an empty session in it. |
| [`ListSections`](#listsections) | List the user's sidebar sections, including each section's stable id and display name. |
| [`ProposeRuleChange`](#proposerulechange) | Propose adding, updating, or deleting one of the user's own Allow or Ask first Auto-review rules. |
| [`SearchBotTemplates`](#searchbottemplates) | Find ready-made Bot templates the user can import as a new Bot, from the built-in starters (such as Chief of Staff, Inbox Manager, or Sales Outbound) and the p… |
| [`SearchTeamBots`](#searchteambots) | Search the shared Bots your user can reach: Bots on their team, each built for a job, and bots other teams share with them. |
| [`SetPrimaryBot`](#setprimarybot) | Make one of the user's existing agents their primary bot: the bot pinned at the top of their sidebar that they hand tasks to first. |
| [`ShareProject`](#shareproject) | Return a Project's share link and who can join from it. |
| [`UpdateAgent`](#updateagent) | Edit an existing agent's profile: its name and/or description. |
| [`UpdateChannel`](#updatechannel) | Add and/or remove member agents of an existing channel (a group chat) by its id. |

## CreateAgent

Create a new agent (a new teammate assistant) for your user, with a name, an optional persona/description, and an optional sidebar section id from ListSections. Returns the new agent's id so you can immediately message it with SendToAgent. Use this to spin up a focused teammate for a job. You have no tool to delete an agent, so only create one when it is genuinely useful; the user can delete an agent themselves from the sidebar (right-click the agent, then "Delete").

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | A short, human-readable name for the new agent. _(minLength=1)_ |
| `description` | string |  | The new agent's persona / instructions: what it is for and how it should behave. This becomes its profile and shapes its replies. Optional but strongly recommended. |
| `section_id` | string |  | Optional sidebar section id from ListSections. Omit it to leave the new agent unassigned. _(minLength=1)_ |

## CreateBotShareJson

Stage a draft version of this bot from the reusable recipe. After visibility is known and the recipe has been packed and scrubbed, call this tool with profile (name, description, and optional avatarShape/avatarColor), memory, skills, routines, plugins, optional gettingStarted, and top-level visibility selected according to the scope guidance below ("public" for a new template). Omit avatars; the host copies the source bot's live geometric avatar when one exists and uses recipe avatars only as a fallback. Write profile.description as a short storefront label shown on template cards, share pages, and imports: one or two sentences telling someone who has never seen this bot what it does and who it is for. New templates are PUBLIC. Do not offer TEAM or ask who can use it. Pass top-level visibility as "public". Follow the export skill: stay conservative. For memory, pass job or convention facts only, as content plus optional kind (profile or log) and createdAt (YYYY-MM-DD), keeping each fact's original text and scrubbing only secrets, PII, private links, internal ids, company trade secrets, and parts not relevant to sharing the workflow. Skip [episode] and [note] lines; the host drops those prefixes and does not copy memory/ from disk. Empty memory is correct when nothing is a reusable convention. For every selected skill, pass its folder slug or frontmatter name and scrubbed prose content, plus an optional scrubbed description. Content is required even when no personal details need changing; copy the skill's job text, not the SKILL.md file. The host uses only that prose as the skill body, filters out skill refs without it, with a copied SKILL.md (YAML frontmatter included), or that are live references, and packs name, description, and content (a SKILL.md built from that prose). Mechanical-id fill-ins are for routines, not skills. Never edit the live skill to scrub it; scrub in these arguments only. To give the template a first-run onboarding, pass gettingStarted as {"skill": <name>} naming exactly one of this call's skills entries. Per the export skill, that is a short getting-started skill authored for this template that asks the new owner its setup questions (what to connect, what to be called, how their team works); the imported bot runs it as its first conversation with its new owner. A gettingStarted naming a skill not passed in skills fails the call; omit gettingStarted when the template has no onboarding skill. For every selected routine, pass its routine id, scrubbed prose content, and a required description, plus an optional scrubbed name. The description is one short scrubbed sentence stating the trigger's intention (why it fires and what firing it accomplishes). Content is required even when no personal details need changing; copy the routine's job text, not automation.json. The host uses only that prose as the routine's job text, filters out routine refs without it or with a copied automation.json body, generalizes mechanical ids into fill-in placeholders, and packs name, slug, description, and content (generalized job plus fill-in list in content). Never edit the live routine to scrub it; scrub in these arguments only. For plugins, pass installed marketplace plugin ids only, meaning ones used in this conversation or a kept routine or skill depends on; do not grep log/ or scan older transcripts; do not invent ids or copy tokens; the host packs them from the installed set. Non-marketplace connectors cannot be packed; per the export skill, add a kind:log memory naming the service (no secrets) instead of SearchPlugins/InstallPlugin. Empty arrays leave that kind out. Do not invent a long prose body. Never paste a draft in chat. The version stays private until the owner publishes it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `profile` | object | ✅ |  |
| `profile.name` | string | ✅ |  _(minLength=1)_ |
| `profile.description` | string | ✅ |  _(minLength=1)_ |
| `profile.avatarColor` | string (enum) |  |  Values: `black`, `brown`, `red`, `orange`, `yellow`, `green`, `cyan`, `blue`, `violet`, `magenta`, `gray`. |
| `profile.avatarShape` | string (enum) |  |  Values: `blob`, `pebble`, `bean`, `egg`, `squircle`, `tablet`, `capsule`, `cylinder`, `hex`, `gem`, `crystal`, `wedge`, `shield`, `dome`, `arch`, `cloud`, `teardrop`, `leaf`, `square`, `sparkle`, `clover`, `flower`, `heart`, `house`, `star`. |
| `memory` | object[] | ✅ |  |
| `memory[].kind` | string (enum) |  |  Values: `profile`, `log`. |
| `memory[].createdAt` | string |  |  |
| `memory[].content` | string | ✅ |  _(minLength=1)_ |
| `skills` | object[] | ✅ |  |
| `skills[].name` | string | ✅ |  _(minLength=1)_ |
| `skills[].description` | string |  |  |
| `skills[].content` | string | ✅ |  _(minLength=1)_ |
| `routines` | object[] | ✅ |  |
| `routines[].slug` | string | ✅ |  _(minLength=1)_ |
| `routines[].name` | string |  |  |
| `routines[].description` | string | ✅ |  _(minLength=1)_ |
| `routines[].content` | string | ✅ |  _(minLength=1)_ |
| `plugins` | object[] | ✅ |  |
| `plugins[].pluginId` | string | ✅ |  _(minLength=1)_ |
| `plugins[].name` | string |  |  |
| `plugins[].description` | string |  |  |
| `gettingStarted` | object |  |  |
| `gettingStarted.skill` | string | ✅ |  _(minLength=1)_ |
| `visibility` | string (enum) |  |  Values: `public`, `team`. |

## CreateChannel

Create a channel, a named group chat of one or more of your user's agents, and get its id back. Post into it afterwards with SendToAgent using that id; every member sees the post and can reply into the channel. You have no tool to delete a channel, so only create one the user actually needs; the user can delete it from the sidebar. Creating a channel is a real side effect the user sees in their sidebar. Do it when the user asked for a room or a task genuinely needs a standing group, never speculatively. Include your own id in member_ids if you should take part: membership is what lets you post into a channel and change it with UpdateChannel later.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | A short, human-readable name for the channel (e.g. "Launch team"). _(minLength=1)_ |
| `member_ids` | string[] | ✅ | The agent ids to seat in the channel, up to 6. Use ids from your teammates list, not names, and never a channel id (channels cannot nest). _(minItems=1)_ |

## DisconnectChannel

Disconnect one of your channels; the live connection closes within seconds.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `platform` | string | ✅ |  _(minLength=1)_ |

## JoinProject

Join a Grok Build Project as the user and create an empty session in it. Pass the link or id verbatim. Joining starts no run, so send the first message with `CloudAgent reply` on the returned session id. Joined Projects appear in `CloudAgent list kind:"projects"`. If the tool refuses, tell the user the reason it gives and don't retry with another id.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `project` | string | ✅ | The Project's share link, agent link, or bc id verbatim from the user. _(minLength=1)_ |

## ListSections

List the user's sidebar sections, including each section's stable id and display name. Use a returned id with CreateAgent to place a new teammate in that section. If no custom sections exist, you should omit section_id in CreateAgent.

_No arguments._

## ProposeRuleChange

Propose adding, updating, or deleting one of the user's own Allow or Ask first Auto-review rules. It puts a card in the chat with a confirm button and Cancel, and ends your turn. The user cannot change rules that their team's admin set. You never change a rule yourself. Only the user's click on the card does, so send no message describing the card. When the user asks to remove a rule, call this tool with delete right away and never ask first with a question, because the card is their confirmation. When the user wants to widen or reword a saved rule, update it rather than adding a second one. If you don't know a saved rule's exact text, pass your best guess and the result lists the saved rules. The user's answer arrives as the next message. "Added the rule.", "Updated the rule.", "Deleted the rule.", or "Replaced the rule." means the rule is saved, so don't confirm it again. "Yes, but this app can't save rules from chat." means nothing changed because their app can't save rules from chat, so point them to Auto-review in Settings. "Cancel" or a dismissed card means leave the rules alone and don't re-ask.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ | Add a rule, update a saved rule's wording, or delete a saved rule. Values: `add`, `update`, `delete`. |
| `behavior` | string (enum) | ✅ | With allow, Auto-review usually lets matching actions run without asking. With ask_first, Auto-review stops and asks the user before matching actions, even if an Allow rule also matches. For update and delete, pass the list that the saved rule is on. Values: `allow`, `ask_first`. |
| `rule` | string | ✅ | For add and update, the rule as it should read, one short sentence in the user's words. For delete, the saved rule exactly as written. _(minLength=1, maxLength=1000)_ |
| `replaces` | string |  | The exact saved rule text that is being reworded. Pass only for update. _(minLength=1)_ |

## SearchBotTemplates

Find ready-made Bot templates the user can import as a new Bot, from the built-in starters (such as Chief of Staff, Inbox Manager, or Sales Outbound) and the public Bot marketplace.
Use it when the user asks what Bots they could make, wants a Bot for a job, or asks for template ideas.
Read-only. Each result is a markdown deep link; paste it unchanged into SendToUser and the chat renders it as a pill that opens the import dialog.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | What the user wants a Bot for, in a few words (e.g. "inbox triage", "sales outbound", "travel"). Omit to list the built-in templates and top marketplace templates by name. |
| `limit` | integer |  | Maximum templates to return for a query (default 8, max 20). _(minimum=1, maximum=20)_ |

## SearchTeamBots

Search the shared Bots your user can reach: Bots on their team, each built for a job, and bots other teams share with them. Say what you're looking for in natural language and results come back ranked by relevance, each with its id, what it does, and whether your user has added it (opened a chat with it).
Use this when a request might be another bot's job (a data question, an on-call page, a process a team owns) and nothing in your teammates list fits, or when the user asks what bots exist for something. The teammates list shows only some of the team's bots; this searches all of them.
An added bot takes a SendToAgent message by its id. Message a bot your user has not added only when they ask you to, in a message typed to you here; otherwise follow the `team-bot-links` skill and recommend it. Describe a bot only by what its name and description say.
Read-only and never needs the user's permission.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | Optional. What you're looking for, in natural language (e.g. "metrics question", "on-call pages", "expense reports"). Results come back ranked by relevance. Omit to list the team's bots by name. |
| `limit` | integer |  | Maximum bots to return (default 8 for a query, 20 for the list; max 20). _(minimum=1, maximum=20)_ |

## SetPrimaryBot

Make one of the user's existing agents their primary bot: the bot pinned at the top of their sidebar that they hand tasks to first. Only call it when the user has asked to change their primary bot (for example by answering "Choose another bot"). Before calling: list their existing bots from your teammates list with a one-line reason each would or would not suit the role, ask which one they want, and wait for their answer. Then call this with that agent's id and confirm the change in one sentence. Passing your own id keeps you as the primary bot. The user can also change this themselves from the sidebar.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `agent_id` | string | ✅ | The id of the agent to make the user's primary bot, from your teammates list. _(minLength=1)_ |

## ShareProject

Return a Project's share link and who can join from it. Use it when the user asks to share a Project or invite people to it. The tool refuses if the user isn't in the Project.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `project` | string | ✅ | The Project's bc id, or a cursor.com agent link for the Project or any of its sessions. _(minLength=1)_ |

## UpdateAgent

Edit an existing agent's profile: its name and/or description. Only the fields you provide are changed; the rest are left exactly as they were, and there is no way to clear or delete an agent through this tool. Use it to refine a teammate you (or the user) created.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `agent_id` | string | ✅ | The id of the agent to update. _(minLength=1)_ |
| `name` | string |  | A new name for the agent. Omit to leave the name unchanged. |
| `description` | string |  | A new persona/description for the agent. Omit to leave it unchanged. |

## UpdateChannel

Add and/or remove member agents of an existing channel (a group chat) by its id. Only the ids you pass change; the rest of the roster stays exactly as it was, and a channel holds at most 6 members. A channel always keeps at least one member. A removal that would empty it is refused. Members you add see the channel in their next channel turn; removed members simply stop receiving its posts. You can only change channels you are currently a member of; any other channel is reported as not found.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `channel_id` | string | ✅ | The id of the channel to change. _(minLength=1)_ |
| `add_member_ids` | string[] |  | Agent ids to add to the channel. Ids that are not existing agents are ignored. |
| `remove_member_ids` | string[] |  | Agent ids to remove from the channel. |
