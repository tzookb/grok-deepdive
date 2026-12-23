# `skills` (claude)

Instruction packs. The name and description are always in context, and the Skill tool loads the instructions.

**27 tools**

| Tool | Summary |
|---|---|
| [`cowork-plugin-management:cowork-plugin-customizer`](#cowork-plugin-managementcowork-plugin-customizer) | Customize a Claude Code plugin for a specific organization's tools and workflows. |
| [`cowork-plugin-management:create-cowork-plugin`](#cowork-plugin-managementcreate-cowork-plugin) | Guide users through creating a new plugin from scratch in a cowork session. |
| [`dataviz`](#dataviz) | Use this skill whenever you are about to create ANY chart, graph, plot, dashboard, or data visualization, in ANY output medium — an HTML or React artifact, inl… |
| [`cowork-plugin`](#cowork-plugin) | Create a new Cowork plugin from scratch, or customize an installed plugin for a specific organization. |
| [`explain-usage`](#explain-usage) | Explain where this session's tokens went, with one simple chart in plain language. |
| [`setup-claude`](#setup-claude) | Guided setup — pick a role, install a matching plugin, try a skill, connect tools. |
| [`plugin-authoring`](#plugin-authoring) | Make a mod: a change to Claude's own interface or behaviour, such as a theme, a panel or pane that stays beside the chat and updates, a band, status line, toas… |
| [`anthropic-skills:android-widget-builder`](#anthropic-skillsandroid-widget-builder) | Makes, changes or fixes a Home Screen widget for the Claude app on Android. |
| [`anthropic-skills:iphone-widget-builder`](#anthropic-skillsiphone-widget-builder) | Makes a Home or Lock Screen widget for the Claude app on iPhone or iPad. |
| [`anthropic-skills:video-making`](#anthropic-skillsvideo-making) | Use this skill before making a new video. |
| [`anthropic-skills:artifact-emulator`](#anthropic-skillsartifact-emulator) | See a visual artifact (design, slide deck, page, video, etc) the way the user will, when they ask how it looks or you want to check your visual work. |
| [`anthropic-skills:docs`](#anthropic-skillsdocs) | docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, lette… |
| [`anthropic-skills:google-workspace`](#anthropic-skillsgoogle-workspace) | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. |
| [`anthropic-skills:computer-use`](#anthropic-skillscomputer-use) | Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), … |
| [`anthropic-skills:deep-research`](#anthropic-skillsdeep-research) | Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history,… |
| [`anthropic-skills:import-memory`](#anthropic-skillsimport-memory) | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. |
| [`anthropic-skills:morning`](#anthropic-skillsmorning) | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. |
| [`anthropic-skills:skill-creator`](#anthropic-skillsskill-creator) | Create new skills, modify and improve existing skills, and measure skill performance. |
| [`anthropic-skills:xlsx`](#anthropic-skillsxlsx) | Use this skill any time a spreadsheet file is the primary input or output. |
| [`anthropic-skills:pptx`](#anthropic-skillspptx) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. |
| [`anthropic-skills:pdf`](#anthropic-skillspdf) | Use this skill whenever the user wants to do anything with PDF files. |
| [`anthropic-skills:docx`](#anthropic-skillsdocx) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). |
| [`anthropic-skills:file-reading`](#anthropic-skillsfile-reading) | Use this skill when a file has been uploaded but its content is NOT in your context — only its path at /mnt/user-data/uploads/ is listed in an uploaded_files b… |
| [`anthropic-skills:frontend-design`](#anthropic-skillsfrontend-design) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. |
| [`anthropic-skills:pdf-reading`](#anthropic-skillspdf-reading) | Use this skill when you need to read, inspect, or extract content from PDF files — especially when file content is NOT in your context and you need to read it … |
| [`anthropic-skills:product-self-knowledge`](#anthropic-skillsproduct-self-knowledge) | Read this before searching the web for any question about using the Claude app: it has notes on new and changed features (where they are, who gets them, admin … |
| [`anthropic-skills:chrome-browser`](#anthropic-skillschrome-browser) | Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the… |

## cowork-plugin-management:cowork-plugin-customizer

Customize a Claude Code plugin for a specific organization's tools and workflows. Use when: customize plugin, set up plugin, configure plugin, tailor plugin, adjust plugin settings, customize plugin connectors, customize plugin skill, tweak plugin, modify plugin configuration.

Load first: `Skill({ skill: "cowork-plugin-management:cowork-plugin-customizer" })`


## cowork-plugin-management:create-cowork-plugin

Guide users through creating a new plugin from scratch in a cowork session. Use when users want to create a plugin, build a plugin, make a new plugin, develop a plugin, scaffold a plugin, start a plugin from scratch, or design a plugin. This skill requires Cowork mode with access to the outputs directory for delivering the final .plugin file.

Load first: `Skill({ skill: "cowork-plugin-management:create-cowork-plugin" })`


## dataviz

Use this skill whenever you are about to create ANY chart, graph, plot, dashboard, or data visualization, in ANY output medium — an HTML or React artifact, inline SVG, plotting code in any library (matplotlib, plotly, d3, Recharts, …), an image/PNG you will render and upload, or a chart shared into Slack. Read it BEFORE writing the first line of chart code, choosing chart colors, building a stat tile / meter / KPI row, or laying out a dashboard. When the destination is a first-party document connector (host-designated, never self-described) that renders live charts, hand it the rows (inline, or as an uploaded data file the chart cites) rather than a rendered PNG/SVG — a picture of a chart loses hover, data inspection and per-value comments. Produces visualizations that read as one system — elegant, accessible, consistent in light and dark — using a brand-neutral placeholder palette you swap for your own. Teaches a design-system-agnostic method: a form heuristic, a color formula with a runnable validator, mark specs, and interaction rules. A validated default palette is documented in `references/palette.md` — swap that file's values for your brand's. Triggers on: "chart", "graph", "plot", "data viz", "visualization", "dashboard", "analytics", "visualize data", "categorical colors", "sequential / diverging palette", "stat tile", "sparkline", "heatmap", "legend", "axis", "tooltip", "chart colors", "color by series".

Load first: `Skill({ skill: "dataviz" })`


## cowork-plugin

Create a new Cowork plugin from scratch, or customize an installed plugin for a specific organization. Use when: customize plugin, set up plugin, configure plugin, tailor plugin, adjust plugin settings, customize plugin connectors, customize plugin skill, tweak plugin, modify plugin configuration, create a plugin, build a plugin, make a new plugin, develop a plugin, scaffold a plugin.

Load first: `Skill({ skill: "cowork-plugin" })`


## explain-usage

Explain where this session's tokens went, with one simple chart in plain language. Use when: explain usage, explain my usage, where did my tokens go, token usage breakdown, what used the most tokens.

Load first: `Skill({ skill: "explain-usage" })`


## setup-claude

Guided setup — pick a role, install a matching plugin, try a skill, connect tools. Use when: set up claude, setup claude, set up cowork, setup cowork, get started with claude, claude onboarding.

Load first: `Skill({ skill: "setup-claude" })`


## plugin-authoring

Make a mod: a change to Claude's own interface or behaviour, such as a theme, a panel or pane that stays beside the chat and updates, a band, status line, toast, slash command, or hook on tool calls. Use to make, change or debug a mod or its hooks module.

Load first: `Skill({ skill: "plugin-authoring" })`


## anthropic-skills:android-widget-builder

Makes, changes or fixes a Home Screen widget for the Claude app on Android. On Android (a tool, loaded or deferred, has alarm_create_v0 in its name) "make me a widget" means this: ALWAYS load it before any other skill, tool or question, never iphone-widget-builder, artifact-design or show_widget, for any "widget", new or theirs, whatever it shows (Gmail, the weather, a countdown, a scoreboard, a game), also if memory, preferences or its type name an iPhone. Elsewhere only if their message or the artifact's type names Android. Never on an iPhone (the mobile app with no such tool). Not if they ask for an iPhone widget, a web page, app code, a mockup or another app's widget, or ask about widgets. Load it alone, before any web search.

Load first: `Skill({ skill: "anthropic-skills:android-widget-builder" })`


## anthropic-skills:iphone-widget-builder

Makes a Home or Lock Screen widget for the Claude app on iPhone or iPad. Use it for an iPhone, iPad or iOS widget, and to change or fix their Claude widget, also by a comment on its artifact. Else go by device. Android (a tool, loaded or deferred, has alarm_create_v0 in its name): never. iPhone (any other chat in the mobile app, or such a tool has claude-device__reminder_create): for any "widget", whatever it shows, a Control Center or Action button, or live info on the Home or Lock Screen, by the clock, in StandBy, Today View or a Smart Stack. It is no ordinary artifact unless they say so. Web or computer: only for "Home Screen widget" or "Lock Screen widget". Not for a web page, app code, a mockup, a watch, another product's widget or a question on widgets. Load it alone, before any web search.

Load first: `Skill({ skill: "anthropic-skills:iphone-widget-builder" })`


## anthropic-skills:video-making

Use this skill before making a new video. Not for editing a video file the user supplied.

Load first: `Skill({ skill: "anthropic-skills:video-making" })`


## anthropic-skills:artifact-emulator

See a visual artifact (design, slide deck, page, video, etc) the way the user will, when they ask how it looks or you want to check your visual work.

Load first: `Skill({ skill: "anthropic-skills:artifact-emulator" })`


## anthropic-skills:docs

docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contract, policy, form, template, worksheet, essay, handbook, guide, how-to, cheat sheet, SOP or other writing to keep, share, collaborate on, send, submit, print or sign; a doc exports to Word, PDF, Markdown or Google Docs, so needing a file to send, attach, upload, submit or print is no reason to pick Word, and a file nobody asked for is a doc, not Word; a plan, comparison, summary or notes asked in chat stays in chat; a pasted claude.ai artifact link may be a doc: check with docs tools first; Word or another file format named, tracked changes wanted, or a .docx to change or use as a template → that format's skill): making one → if no docs-connector instructions are in context, call its `guide` (topic.instructions) first; then create the doc (headings only, no body) before any search, file read or plan, even with files attached.

Load first: `Skill({ skill: "anthropic-skills:docs" })`


## anthropic-skills:google-workspace

Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. Use this skill whenever the user wants to create or change a Google Doc, Sheet or Slides file in their Google Drive. Triggers include: a request that names Google Docs, Sheets, Slides or Drive and asks to make, edit, format, copy, rename, move or trash a file; a docs.google.com link with a request to change that file, even a one-line fix or suggested edits; and any follow-up change to a Google file from earlier in the chat, even "change it" or "add a tab". Includes helper scripts for document positions, cell ranges and slide layout. However, if the user asks for a doc, deck or spreadsheet without naming Google, or gives a Google file only as source material for something new, use Claude's own output type instead. Do NOT use for read-only questions about a Google file, or for Word, Excel, PowerPoint or PDF files.

Load first: `Skill({ skill: "anthropic-skills:google-workspace" })`


## anthropic-skills:computer-use

Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at their screen, or for "computer use". Computer use (desktop control) lets Claude take screenshots of the person's desktop and control it with clicks, typing and scrolling through the Claude desktop app; its tools are named mcp__computer-use__* when the session runs in the desktop app and mcp__remote-devices__computer_* when a cloud session is linked to the person's computer; before computer use is turned on for a conversation there may be no such tools, only an enable__mcp__remote-devices__computer tool, which turns it on. It covers turning it on, picking the right tool, the access flow, and the safety rules for tiered apps, links and financial actions. It is not for websites, which go through Claude in Chrome or the built-in browser and their own skills.

Load first: `Skill({ skill: "anthropic-skills:computer-use" })`


## anthropic-skills:deep-research

Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understanding markets or industries, or reviewing literature or studies and (2) synthesizing that research into a comprehensive, narrative report. If you're planning to search the web or internal knowledge bases, consider using this skill. This skill coordinates research subagents, so use it only when you have a tool for spawning subagents (the Agent or Task tool); otherwise, research the question directly.

Load first: `Skill({ skill: "anthropic-skills:deep-research" })`


## anthropic-skills:import-memory

Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data.

Load first: `Skill({ skill: "anthropic-skills:import-memory" })`


## anthropic-skills:morning

Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set up their morning brief, or if they invoke /morning by name. A question about their day, schedule, or calendar is not by itself a request for the brief; answer it directly instead.

Load first: `Skill({ skill: "anthropic-skills:morning" })`


## anthropic-skills:skill-creator

Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's description for better triggering accuracy.

Load first: `Skill({ skill: "anthropic-skills:skill-creator" })`


## anthropic-skills:xlsx

Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns, computing formulas, formatting, charting, cleaning messy data); create a new spreadsheet from scratch or from other data sources; or convert between tabular file formats. Trigger especially when the user references a spreadsheet file by name or path — even casually (like "the xlsx in my downloads") — and wants something done to it or produced from it. Also trigger for cleaning or restructuring messy tabular data files (malformed rows, misplaced headers, junk data) into proper spreadsheets. The deliverable must be a spreadsheet file. Do NOT trigger when the primary deliverable is a Word document, HTML report, standalone Python script, database pipeline, or Google Sheets API integration, even if tabular data is involved.

Load first: `Skill({ skill: "anthropic-skills:xlsx" })`


## anthropic-skills:pptx

Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations as PowerPoint (.pptx) files; reading, parsing, or extracting text from any .pptx or .potx file (even if the extracted content will be used elsewhere, like in an email, summary, or creating a different type of slide deck); editing, modifying, or updating existing presentations; combining or splitting slide files; working with templates (.potx), layouts, speaker notes, or comments. Trigger whenever the user asks for a PowerPoint or .pptx file, or references a .pptx or .potx filename, regardless of what they plan to do with the content afterward. However, when the user asks for a deck, slides, a slide deck, or a presentation without naming a file format, default to using a dedicated slide-deck artifact type or a separate slides skill if this session offers one; otherwise, use this skill.

Load first: `Skill({ skill: "anthropic-skills:pptx" })`


## anthropic-skills:pdf

Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding watermarks, creating new PDFs, filling PDF forms, encrypting/decrypting PDFs, extracting images, and OCR on scanned PDFs to make them searchable. If the user mentions a .pdf file or asks to produce one, use this skill.

Load first: `Skill({ skill: "anthropic-skills:pdf" })`


## anthropic-skills:docx

Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of Microsoft Word Documents, such as 'Word doc', 'word document', '.docx', '.dotx', 'microsoft doc'. Also use when extracting or reorganizing content from .docx or .dotx files, inserting or replacing images in documents, find-and-replace in Word files, working with tracked changes or comments, or converting content into a polished Word document. If the user asks for a deliverable as a Word or .docx file (to download, email or print), use this skill. However, if they ask for a document, page, report, memo, or notes WITHOUT naming a file format and the session offers Claude's own dedicated document or page skill or connector, use that instead, even if they will email or print it. Do NOT use for PDFs, spreadsheets, Google Docs, or coding unrelated to document generation.

Load first: `Skill({ skill: "anthropic-skills:docx" })`


## anthropic-skills:file-reading

Use this skill when a file has been uploaded but its content is NOT in your context — only its path at /mnt/user-data/uploads/ is listed in an uploaded_files block. This skill is a router: it tells you which tool to use for each file type (pdf, docx, xlsx, csv, json, images, archives, ebooks) so you read the right amount the right way instead of blindly running cat on a binary. Triggers: any mention of /mnt/user-data/uploads/, an uploaded_files section, a file_path tag, or a user asking about an uploaded file you have not yet read. Do NOT use this skill if the file content is already visible in your context inside a documents block — you already have it.

Load first: `Skill({ skill: "anthropic-skills:file-reading" })`


## anthropic-skills:frontend-design

Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults.

Load first: `Skill({ skill: "anthropic-skills:frontend-design" })`


## anthropic-skills:pdf-reading

Use this skill when you need to read, inspect, or extract content from PDF files — especially when file content is NOT in your context and you need to read it from disk. Covers content inventory, text extraction, page rasterization for visual inspection, embedded image/attachment/table/form-field extraction, and choosing the right reading strategy for different document types (text-heavy, scanned, slide-decks, forms, data-heavy). Do NOT use this skill for PDF creation, form filling, merging, splitting, watermarking, or encryption — use the pdf skill instead.

Load first: `Skill({ skill: "anthropic-skills:pdf-reading" })`


## anthropic-skills:product-self-knowledge

Read this before searching the web for any question about using the Claude app: it has notes on new and changed features (where they are, who gets them, admin settings). Stop and consult this skill whenever your response would include specific facts about Anthropic's products. Covers: Claude Code (how to install, Node.js requirements, platform/OS support, MCP server integration, configuration), Claude API (function calling/tool use, batch processing, SDK usage, rate limits, pricing, models, streaming), Claude.ai (Pro vs Team vs Enterprise plans, feature limits), and Claude Science (desktop app sign-in, finding or moving its projects). Trigger this even for coding tasks that use the Anthropic SDK, content creation mentioning Claude capabilities or pricing, or LLM provider comparisons. Any time you would otherwise rely on memory for Anthropic product details, verify here instead — your training data may be outdated or wrong.

Load first: `Skill({ skill: "anthropic-skills:product-self-knowledge" })`


## anthropic-skills:chrome-browser

Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser extension, or the external browser) and which acts in the person's real Chrome with their own sign-ins; before those tools are turned on there may be a single enable__mcp__claude-in-chrome tool instead. It covers loading the tools in one ToolSearch call, listing the tabs Claude can use and working in a new tab, site permissions, GIF recordings, console logs, dialogs to avoid, and when to stop and ask. It is not for the built-in browser (mcp__Claude_Browser__* or mcp__remote-devices__Claude_Browser__* tools), which has its own skill, and it does not decide which browser to use.

Load first: `Skill({ skill: "anthropic-skills:chrome-browser" })`

