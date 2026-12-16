# `cursor.box` (cursor)

Built in: your own machine: background commands, files on and off it, and other machines.

- AwaitShell: Use to sleep and check shell progress. Never sleep using shell.
- CopyBotFile: List the bot's Files, or copy one by name onto your box.
- CopyFromBox: Copy a file from your box onto the user's computer.
- CopyToBox: Copy a file from the user's computer onto your box.
- DownloadFile: Fetch a Drive/OneDrive/SharePoint/Gmail/Outlook file or a Greenhouse attachment url. Not other URLs.
- request_box_help: Hand your box's desktop to the user for a sign-in or manual step.
- Screenshot: See your box desktop screen, read-only: where a flow landed, or after the user hands the box back.
- UploadFile: Send a box file to Google Drive, OneDrive, SharePoint, Gmail, or Outlook.

**9 tools**

| Tool | Summary |
|---|---|
| [`AwaitShell`](#awaitshell) | Check or poll a backgrounded shell job. |
| [`CopyBotFile`](#copybotfile) | Copy one file from the bot's Files library onto your box. |
| [`CopyFromBox`](#copyfrombox) | Copy a file of any type up to 100 MiB, byte for byte, from your box onto the user's selected computer. |
| [`CopyToBox`](#copytobox) | Copy a file from the user's computer into your box, verbatim. |
| [`DownloadFile`](#downloadfile) | Fetch a file from one of the user's connected services onto your computer using the account they already connected. |
| [`ListMachines`](#listmachines) | List the user's registered machines with their machineId, label, kind (desktop, ios, or android), and current local-exec connection status. |
| [`request_box_help`](#request_box_help) | Hand your box's desktop to the user for a step a form cannot do: single sign-on through another company's sign-in page, a passkey, a captcha the subagent tried… |
| [`Screenshot`](#screenshot) | Capture the current box desktop screen without interacting with it. |
| [`UploadFile`](#uploadfile) | Send a file from your computer to one of the user's connected services using the account they already connected. |

## AwaitShell

Check or poll a backgrounded shell job. For work that does not have a shell id, you can omit the shell_id arg to sleep for the full `block_until_ms` duration (prefer this over sleeping in the shell, because it renders nicely to the user). At the end of your turn, you will be notified about any unawaited jobs that completed. If you think a job completed (e.g. because you killed it), observe it with AwaitShell to skip the notification, because stale notifications can confuse the user.

Prefer NOT to poll reflexively with AwaitShell. Multitask on independent work while backgrounded jobs run, or finish your turn and rely on the end-of-turn completion notification. Poll with AwaitShell only when one of the following is true:
- Your very next step is blocked on this specific job's result and you have no other productive work to do, OR
- The task requires close monitoring (see shell guidance below).
- Never poll a task whose tool result says it was "manually backgrounded by the user".
- NEVER USE THIS TO POLL OR WAIT VACUOUSLY FOR A SUBAGENT LAUNCHED WITH THE Subagent TOOL. Rely on the end-of-turn completion notification instead (it is delivered as soon as the subagent finishes; guessing a wait time is inefficient).
- Shell: only poll with AwaitShell when the command requires close monitoring. Close monitoring means a long-running job that can silently hang, degrade, or need a course correction before it completes, e.g. training runs, eval runs, deployments, long builds, datagen pipelines, DB migrations, large data transfers. For fire-and-forget commands (tests, installs, dev servers/watchers, short scripts, etc.) the completion notification is enough. Start them, keep working, and only poll with AwaitShell later if you end up blocked on the result.
- Shell sanity check (regardless of close monitoring): when you spawn a command directly into the background (`block_until_ms: 0`), do a single status check by reading the output file to confirm the command didn't fail to start. This is a one-shot smoke check, not a polling loop.
- Shell close-monitoring guidance (only applies in the close-monitoring case above):
  - HARD STOPPING CONSTRAINT: once you've decided to actively poll, don't stop until (a) the job terminates, (b) the command reaches a healthy steady state (only for non-terminating commands, e.g. dev server/watcher), or (c) the command is hung; follow the hang guidance below.
  - Waiting until a regex matches the output can be useful for e.g. known startup/status/error logs.
  - Size `block_until_ms` to the command's expected runtime. When waiting further, avoid round 5-minute waits: prefer slices of 60-270s, which keep the prompt cache warm.
  - Output file header has `pid` and `running_for_ms` (updated every 5000ms).
  - When finished, footer with `exit_code` and `elapsed_ms` appears (regex only matches the body, not header/footer).
  - If the command is taking longer than expected and appears hung (use judgment based on command type), kill the process if safe to do so using the pid in the header. If possible, fix the hang and proceed.

Omit machineId for a command started on your box. For a command started on one of the user's computers, pass the same machineId that was used for the Shell call.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `shell_id` | string |  | Optional shell id to poll. If omitted, this tool sleeps for the full block_until_ms duration and then returns. Required when block_until_ms is 0. |
| `block_until_ms` | number |  | Max sleep time to block before returning (in milliseconds). Defaults to 30000ms. Set to 0 only together with shell_id, for a non-blocking status check of that shell. Must not exceed 780000 (13 minutes). _(maximum=780000)_ |
| `pattern` | string |  | Block until the regex matches stdout/stderr stream (or task completes). Matches anywhere in the shell output, not just new output. Will not match terminal file headers or footers, e.g. exit_code. Accepts RE2 regex syntax (no lookahead, lookbehind or backreferences), compiled in multiline mode so ^ and $ match at line boundaries. |
| `machineId` | string |  | Registered machine identifier. |

## CopyBotFile

Copy one file from the bot's Files library onto your box. The bot's Files are the files its owners added for the bot to use in every chat; this is the way to open one in a chat where they are not already on your box.
Pass the file's name exactly as listed; omit `name` to list the files. The result says where the file landed; open it from there like any other box file.
Only the bot's Files can be copied: a path, a folder, or any other file is refused.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string |  | The file's name exactly as the bot's Files list shows it, e.g. "pricing.pdf". A name only, never a path. Omit it to list the files. |

## CopyFromBox

Copy a file of any type up to 100 MiB, byte for byte, from your box onto the user's selected computer. Machine-targeted Shell, editors, and local apps can then open the file on disk. Use this to hand the user a file that you generated or downloaded, such as a spreadsheet, report, log, or archive. Use SendToUser with the box path instead when showing an image, video, or attachment inline in chat. Pass box_path and the computer's machineId to write the file into that computer's working directory under its original filename by default. To choose another destination, also pass computer_path.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `box_path` | string | ✅ | Path of the file in your box, absolute such as /workspace/report.pdf or relative to /workspace, up to 100 MiB and copied byte for byte. Expand globs in Shell first. _(minLength=1)_ |
| `computer_path` | string |  | Destination path on the user's selected computer, absolute or relative to that computer's working directory. Defaults to the original filename in that directory. _(minLength=1)_ |
| `machineId` | string | ✅ | Registered machine identifier. |

## CopyToBox

Copy a file from the user's computer into your box, verbatim. Use this to bring a user's file (any type, up to 100 MiB: a CSV, PDF, archive, image, dataset, binary) onto your box so you can work on it with Shell or Read, or open it in the box browser (parent agents delegate that GUI interaction to computerUse). This is the deliberate way to get a file into the box: the user does not have to drag it into chat first, and unlike reading the file and re-writing it, the bytes are copied exactly (no truncation, binaries are safe). Copy large files one at a time, and wait for each copy to finish before you start the next. Give the file's absolute path on the selected user's computer and its machineId; it lands in /workspace/uploads by default, or at a box_path you choose. Then open it with Shell at the path reported back.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `computer_path` | string | ✅ | Absolute path of the file to pull, on the selected user's computer. Any file type, up to 100 MiB; copied verbatim, so binaries and large files are safe, unlike reading then re-writing it as text. _(minLength=1)_ |
| `box_path` | string |  | Where to put it inside your box. Absolute (e.g. /workspace/data.csv) or relative to /workspace. Omit to land it in /workspace/uploads under its original filename. _(minLength=1)_ |
| `machineId` | string | ✅ | Registered machine identifier. |

## DownloadFile

Fetch a file from one of the user's connected services onto your computer using the account they already connected. The file's bytes go straight from the service to your computer: you never read or paste them, so this works for any size or type up to the limit, and it is the right tool whenever you need to work on a file that lives in one of these services (read it, convert it, attach it, upload it somewhere else). Do not ask a service's own tools to print a file's contents into the conversation; download it and open it locally. The result tells you where the file landed.
connection is the connection's identifier: the same one GetMcpServerStatus lists and that connection's own tools are prefixed with (for example user-onedrive, dashboard-team-1-Google-drive, user-SharePoint-xai or user-Gmail--personal). The service short name (google-drive, onedrive, sharepoint, gmail or outlook) is accepted when exactly one account of that service is connected; with several accounts, name the identifier so the right account is used. Supported today:
- Google Drive: source.fileId is a Drive file id from the Drive listing or search tools. Google Docs, Sheets, Slides and Drawings have no file of their own and are exported as .docx, .xlsx, .pptx and .png; the returned name carries that extension.
- OneDrive: source.fileId is an item id from list_drive_items or search_drive_items, or source.path is a path from the OneDrive root (e.g. "Documents/notes.txt").
- Gmail: source.fileId is "<message id>/<attachment id>", both from get_thread or read_email (each attachment listed on a message carries an id). This is the only way to get an email attachment's bytes; the Gmail tools themselves never return them.
- Outlook: source.fileId is "<message id>/<attachment id>", both from get_mail_message (each attachment it lists carries an id). This is the only way to get an Outlook attachment's bytes; the Outlook tools themselves never return them. source.fileId "<message id>" alone downloads the whole message as raw MIME, an .eml file.
- SharePoint: source.fileId is "{drive_id}/{item_id}" from sharepoint_ls or sharepoint_search_documents. A path is not accepted.
- Greenhouse: source.fileId is an attachment's url exactly as list_attachments returned it, signature included. This is the only way to get a Greenhouse attachment: those links answer only through this connection, so never open them with Shell, curl, WebFetch, the browser or the user's computer, and never ask the user to turn on local execution for one. If the download fails, tell the user what it said.
destination.path is the full path on your computer, name included; omit it to land the file in your downloads folder under the service's file name. A connection that cannot serve files answers with the ones that can.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `connection` | string | ✅ |  _(minLength=1)_ |
| `source` | object | ✅ | Which file to pull. Provide exactly one of fileId or path. |
| `source.fileId` | string |  | Provider file id from that connection's listing or search tools. Google Drive takes ids only. |
| `source.path` | string |  | OneDrive only: file path from the OneDrive root, e.g. "Documents/notes.txt". Provide exactly one of fileId or path. |
| `destination` | object |  | Where the file lands on your computer. |
| `destination.path` | string |  | Absolute path on your computer for the file, name included; only paths under /workspace or your own agent directory (/home/box/agent-data/agents/<your id>) are accepted. Omit to land it in your downloads folder under the service's file name; the result tells you where. An existing file at the path is replaced. |

## ListMachines

List the user's registered machines with their machineId, label, kind (desktop, ios, or android), and current local-exec connection status. Pass a desktop's machineId to Shell, Read, or AwaitShell to use that machine instead of the box, or to CopyToBox and CopyFromBox for file transfers; a phone never takes those tools. A connected phone, or a connected desktop that offers an on-device tool such as location, lists deviceLocalTools, each on-device tool with its state: ready, needs_permission (the machine can still ask for the OS permission), denied (only the machine's Settings app can grant it), or unavailable. A call to a tool still missing its permission posts a permission card in the chat for the user to tap; a machine without deviceLocalTools offers none right now. Messages the user sends from their desktop app carry a "[Sent from machine <machineId>]" note naming the machine they are on; when they don't say which machine to use, default to the one their latest message was sent from.

_No arguments._

## request_box_help

Hand your box's desktop to the user for a step a form cannot do: single sign-on through another company's sign-in page, a passkey, a captcha the subagent tried and could not get past, an approval on another app or device, a QR code, a bank or 3DS confirmation after the card is entered, or a sign-in the user prefers to do themselves. It is the last step of the `sign-in` skill. At a plain username/password login, call GetCredentialProviderStatus first; its result says how to ask for that login. A typed login, card, one-time code, or other private value you cannot read from an inbox goes to RequestUserForm first when it is among your tools, embedded and cross-origin fields included; entering the card itself is the Secure Form. Hand off only when that tool is not offered, the step is not a typed field, or the host refused the form or failed to fill a login, card, one-time code, or other private value, and quote the host's reason as written. For a sign-up where the user lets you pick the password, follow the `sign-in` skill instead of RequestUserForm. Pass one short instruction (no paragraph); the box is surfaced with a "hand back to agent" button and that instruction is shown in chat, then your turn ends. The user does the step on the box and hands it back, and you are resumed automatically, so start by using the read-only Screenshot tool to see what they changed. If the user still holds the box from an earlier request, calling this again replaces that request with the new instruction instead of adding a second one. When the user signs in on the box, you never see their password or code. For classification: domain is the destination app being accessed; when the browser has redirected to an SSO/IdP page (Okta, Google accounts, …), still put the destination app in domain and put the IdP host in idp_domain.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `instruction` | string | ✅ | A short instruction to the user that is shown over the box and in chat, such as "Sign in to your Google account" or "Approve the 2FA prompt". Keep the instruction to one line and write no explanatory paragraph. _(minLength=1)_ |
| `reason` | string (enum) |  | Why the user is needed: "auth" for any sign-in step such as login, SSO, passkey, or 2FA, "captcha" for a captcha that the subagent tried and could not get past, "payment", or "other". The subagent attempts every captcha itself first. Values: `auth`, `captcha`, `payment`, `other`. |
| `domain` | string |  | Destination app or site that the user is trying to access, such as "salesforce.com" or "google.com". On a normal login page, pass the host from the URL bar. On an SSO or IdP page such as Okta, Google accounts, or Azure AD, pass the destination app that started SSO, not the IdP host, and put the IdP host in idp_domain. Omit when unknown or the step is not on a website. |
| `idp_domain` | string |  | When the browser is on an SSO/IdP page, the IdP host from the URL bar (e.g. "anysphere.okta.com", "accounts.google.com", "login.microsoftonline.com"). Omit on a direct app login with no separate IdP. |
| `url` | string |  | The full URL where the user should do the step. The URL must be on the site of domain or on the idp_domain host. Other URLs are ignored. Before the user takes over, the box browser may bring an open tab of that site to the front or open this URL when no tab is open. Omit when the step is not on a website. |
| `connector_gap` | string (enum) |  | Only when calling again after this tool said your user's connector is connected: why it can't do the step (no tool, no access, website-only, tools failed, user asked). Omit otherwise. Values: `missing_tool`, `missing_permission`, `site_only`, `connector_error`, `user_asked`. |

## Screenshot

Capture the current box desktop screen without interacting with it. This tool is read-only. To click, type, scroll, wait, or otherwise drive the desktop, delegate the task to a computerUse subagent. The screenshot is saved to disk; attach that file:// path with SendToUser to show the user.

_No arguments._

## UploadFile

Send a file from your computer to one of the user's connected services using the account they already connected. The file's bytes go straight from your computer to the service: you never read or paste them, so this works for any size or type up to the limit, and it is the right tool whenever the user wants a file you made or downloaded to land in one of these services. Do not read a file and re-create it with that service's own tools; upload it. The result names the created item and, where the service provides one, a link you can hand to the user.
connection is the connection's identifier: the same one GetMcpServerStatus lists and that connection's own tools are prefixed with (for example user-onedrive, dashboard-team-1-Google-drive, user-SharePoint-xai or user-Gmail--personal). The service short name (google-drive, onedrive, sharepoint, gmail or outlook) is accepted when exactly one account of that service is connected; with several accounts, name the identifier so the right account is used. Supported today:
- Google Drive: destination.path is a folder path from My Drive root (e.g. "Reports/2026"; the folders must already exist), or destination.folderId is a Drive folder id from the Drive listing tools. Omit both for My Drive root. A new file is always created; Drive allows several files with one name. destination.convertToGoogleFormat, when true, asks Drive to import a convertible Office or text file as native Docs, Sheets, or Slides on that same create (pptx → Slides, docx → Docs, xlsx → Sheets). Types Drive cannot import stay as the original file. The result mimeType tells you which landed. Default false.
- OneDrive: destination.path is a folder path from the OneDrive root (e.g. "Documents/Reports"; the folders must already exist), or destination.folderId is a folder item id from list_drive_items. Omit both for the root. An existing file with the same name fails the upload unless destination.overwrite is true.
- Gmail: destination.draftId is the id create_draft returned (or one from list_drafts); the file is attached and the id stays the same, so then send that draftId with send_draft (send_message on Google's hosted Gmail). Attach last: Gmail's update_draft removes every attachment it is not handed again, so finish recipients, subject and body before calling UploadFile, and never call update_draft on a draft that already has an attachment (make a new draft and attach again instead). The draft with its attachments must stay under 25 MB.
- Outlook: on the Outlook connection, destination.draftId is the id create_draft returned; then send_draft it. send_mail cannot carry this file. A Gmail or Outlook draft here carries a file; it is not how you draft for review.
- SharePoint: destination.folderId is the drive id from sharepoint_list_drives and is required. destination.path is the folder under that drive (for example "Reports/2026") and is passed together with folderId; omit path to use the drive root. An existing file with the same name fails unless destination.overwrite is true.
destination.name sets the file name; it defaults to the source file's name. Never put a file's contents into a mail tool's attachments argument yourself; that path cannot carry a real file. A connection that cannot receive files answers with the ones that can.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `connection` | string | ✅ |  _(minLength=1)_ |
| `sourcePath` | string | ✅ | Absolute path of the file on your computer, e.g. the path a Shell command or CopyToBox produced. Only files under /workspace or your own agent directory (/home/box/agent-data/agents/<your id>) can be sent; directories are not accepted. _(minLength=1)_ |
| `destination` | object |  | Where the file lands; which fields apply depends on the connection. |
| `destination.path` | string |  | Folder path inside the destination service, e.g. "Reports/2026". Omit to use the service root. For SharePoint this is the folder under the drive named by folderId. |
| `destination.folderId` | string |  | Provider folder id, when you already have one from that connection's listing tools. Google Drive and OneDrive take at most one of path or folderId. SharePoint needs folderId (the drive id) and takes path alongside it. |
| `destination.draftId` | string |  | Gmail and Outlook only: the id of an unsent draft to attach the file to. Not combined with path or folderId. |
| `destination.name` | string |  | File name at the destination. Defaults to the source file's name. |
| `destination.overwrite` | boolean |  | OneDrive and SharePoint only: replace a file that already exists at the destination. Default false: an existing file makes the upload fail so you can pick another name. |
| `destination.convertToGoogleFormat` | boolean |  | Google Drive only: if the file has a Google Workspace equivalent, upload it as that native type on this create (pptx/ppt/odp → Slides, docx/doc/odt/rtf/html/md/txt → Docs, xlsx/xls/ods/csv/tsv → Sheets). Types Drive cannot import stay as the original file. Default false. Other connections ignore this. |
