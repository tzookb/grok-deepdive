# `user-Gmail` (mcp)

**25 tools**

| Tool | Summary |
|---|---|
| [`apply_sensitive_message_label`](#apply_sensitive_message_label) | Move one Gmail message to the trash or mark it as spam; the rest of its thread stays where it is. |
| [`apply_sensitive_thread_label`](#apply_sensitive_thread_label) | Move one whole Gmail thread to the trash or mark it as spam: every message in the thread. |
| [`create_draft`](#create_draft) | Create a Gmail draft (plain text, with an optional HTML alternative). |
| [`create_label`](#create_label) | Create a Gmail user label. |
| [`delete_draft`](#delete_draft) | Delete a Gmail draft permanently (drafts skip the trash; this cannot be undone). |
| [`delete_label`](#delete_label) | Delete a Gmail user label by id, removing it from every message it is applied to (the messages themselves are untouched; system labels cannot be deleted). |
| [`forward`](#forward) | Forward a Gmail message to new recipients, with an optional note above the quoted original: comment as plain text, htmlBody as HTML. |
| [`get_draft`](#get_draft) | Read one Gmail draft: envelope headers and the text body (same extraction as read_email). |
| [`get_me`](#get_me) | Get the signed-in Gmail account's profile (email address, message totals). |
| [`get_thread`](#get_thread) | Get a Gmail thread: every message in order with its envelope, text body (plain text preferred, HTML stripped to text otherwise) and attachment names. |
| [`list_drafts`](#list_drafts) | List the account's Gmail drafts, newest first, with each draft's envelope (to, subject, snippet). |
| [`list_filters`](#list_filters) | List the Gmail account's filters: each filter's id, its matching criteria (from, to, subject, query, negatedQuery, hasAttachment, size) and the action applied … |
| [`list_labels`](#list_labels) | List the Gmail account's labels (system and user) with their ids, for search_emails labelIds filters. |
| [`list_send_as`](#list_send_as) | List the addresses this Gmail account can send from: its own address and its send-as aliases. |
| [`mark_email_spam`](#mark_email_spam) | Mark Gmail mail as spam: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). |
| [`read_email`](#read_email) | Read one Gmail message: envelope headers, the text body (plain text preferred, HTML stripped to text otherwise), and the names of any attachments. |
| [`search_emails`](#search_emails) | Search Gmail with Gmail's own query grammar (e.g. |
| [`send_draft`](#send_draft) | Send an existing Gmail draft by its draft id (from create_draft or list_drafts). |
| [`send_email`](#send_email) | Send a Gmail message (plain text, with an optional HTML alternative and attached files) immediately, without a draft step. |
| [`trash_email`](#trash_email) | Move Gmail mail to the trash: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). |
| [`unmark_email_spam`](#unmark_email_spam) | Unmark Gmail mail as spam: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). |
| [`untrash_email`](#untrash_email) | Restore Gmail mail from the trash: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). |
| [`update_draft`](#update_draft) | Edit a Gmail draft (plain text with an optional HTML alternative and attached files). |
| [`update_email_labels`](#update_email_labels) | Add and/or remove Gmail labels on one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). |
| [`update_label`](#update_label) | Update a Gmail user label's name, visibility, or color by label id (a patch: omitted fields keep their values; system labels like INBOX cannot be updated). |

## apply_sensitive_message_label

Move one Gmail message to the trash or mark it as spam; the rest of its thread stays where it is. To act on a whole thread, use apply_sensitive_thread_label. Returns the message's updated labels as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string | ✅ | The message id, from search_emails or get_thread. _(minLength=1)_ |
| `labelOption` | string (enum) | ✅ | TRASH moves it to the trash (untrash_email reverses it); SPAM marks it as spam, adding SPAM and removing INBOX (unmark_email_spam reverses it). Values: `TRASH`, `SPAM`. |

## apply_sensitive_thread_label

Move one whole Gmail thread to the trash or mark it as spam: every message in the thread. Returns the thread id as JSON (per-message labels via get_thread).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `threadId` | string | ✅ | The thread id, from search_emails. _(minLength=1)_ |
| `labelOption` | string (enum) | ✅ | TRASH moves it to the trash (untrash_email reverses it); SPAM marks it as spam, adding SPAM and removing INBOX (unmark_email_spam reverses it). Values: `TRASH`, `SPAM`. |

## create_draft

Create a Gmail draft (plain text, with an optional HTML alternative). Pass replyToMessageId to draft a reply in that message's thread with correct threading headers; a reply names its recipients like a new email, in to (and cc to reply all). The user reviews and sends drafts themselves unless a send tool is used. Returns the draft id as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `to` | string \| string[] |  | Recipient(s), comma-separated ("a@x.com, b@y.com"). Required, replies included: a reply goes to the original's Reply-To, else its From, as read_email shows them. |
| `cc` | string \| string[] |  | Cc recipient(s), comma-separated. |
| `bcc` | string \| string[] |  | Bcc recipient(s), comma-separated. |
| `subject` | string |  | Subject line. For replies the original message's subject is reused (Re:-prefixed) so Gmail threads the draft; this value is the fallback when the original has no subject. _(default=)_ |
| `body` | string |  | Plain-text message body. Write each paragraph as one line with a blank line between paragraphs; never hard-wrap it to a column width. _(default=, maxLength=1000000)_ |
| `htmlBody` | string |  | Optional HTML version of the same message. When set, the message is sent as multipart/alternative with `body` as its plain-text part and this as its HTML part, both passed through unchanged. _(maxLength=1000000)_ |
| `replyToMessageId` | string |  | Draft a reply to this Gmail message id, threading it correctly. |
| `from` | string |  | Send from this address. Must be the account's own address or one of its verified send-as aliases (see list_send_as). Omit to use the account's default. |
| `attachments` | object[] |  | Files to attach, at most 25 MB together. For a larger file, put a Google Drive link in the body instead. _(maxItems=100)_ |
| `attachments[].content` | string | ✅ | The file's bytes, base64-encoded. _(minLength=1, pattern=^[A-Za-z0-9+/_=\s-]*$)_ |
| `attachments[].filename` | string |  | The name recipients see, e.g. "invoice.pdf". _(minLength=1, maxLength=255)_ |
| `attachments[].mimeType` | string |  | The file's MIME type, e.g. "application/pdf" (default "application/octet-stream"). _(pattern=^[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*\/[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*$)_ |
| `attachments[].inline` | boolean |  | Show this image in the HTML body where htmlBody has <img src="cid:FILENAME"> (a signature logo, for example) instead of listing it as a file. |

## create_label

Create a Gmail user label. Nest with "/" in the name ("Clients/Acme"). Returns the new label (id, name) as JSON; use the id with update_email_labels and search_emails.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | The label name. _(minLength=1, maxLength=225)_ |
| `labelListVisibility` | string (enum) |  | Sidebar visibility (default labelShow). Values: `labelShow`, `labelShowIfUnread`, `labelHide`. |
| `messageListVisibility` | string (enum) |  | Message-list visibility (default show). Values: `show`, `hide`. |
| `textColor` | string |  | Label text color as hex; must be from Gmail's fixed palette, set together with backgroundColor. |
| `backgroundColor` | string |  | Label background color as hex; must be from Gmail's fixed palette, set together with textColor. |
| `colorPreset` | string (enum) |  | Label color from Gmail's preset tiles. textColor and backgroundColor, when set, win over it. Values: `LABEL_COLOR_PRESET_UNSPECIFIED`, `LABEL_COLOR_PRESET_BLACK`, `LABEL_COLOR_PRESET_DARK_GRAY`, `LABEL_COLOR_PRESET_GRAY`, `LABEL_COLOR_PRESET_LIGHT_GRAY`, `LABEL_COLOR_PRESET_WHITE`, `LABEL_COLOR_PRESET_RED`, `LABEL_COLOR_PRESET_ORANGE`, `LABEL_COLOR_PRESET_YELLOW`, `LABEL_COLOR_PRESET_GREEN`, `LABEL_COLOR_PRESET_MINT`, `LABEL_COLOR_PRESET_TEAL`, `LABEL_COLOR_PRESET_BLUE`, `LABEL_COLOR_PRESET_PURPLE`, `LABEL_COLOR_PRESET_PINK`, `LABEL_COLOR_PRESET_DARK_RED`, `LABEL_COLOR_PRESET_DARK_ORANGE`, `LABEL_COLOR_PRESET_DARK_GREEN`, `LABEL_COLOR_PRESET_DARK_BLUE`, `LABEL_COLOR_PRESET_DARK_PURPLE`, `LABEL_COLOR_PRESET_DARK_PINK`, `LABEL_COLOR_PRESET_BROWN`. |
| `autoCreateParentLabels` | boolean |  | Create the missing parent labels of a nested name first, so "Projects/Alpha" also creates "Projects" (default true). |

## delete_draft

Delete a Gmail draft permanently (drafts skip the trash; this cannot be undone). Sent mail is unaffected. Returns a confirmation as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `draftId` | string | ✅ | The draft id to delete. _(minLength=1)_ |

## delete_label

Delete a Gmail user label by id, removing it from every message it is applied to (the messages themselves are untouched; system labels cannot be deleted). This cannot be undone. Returns a confirmation as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `labelId` | string | ✅ | The label id, from list_labels. _(minLength=1)_ |

## forward

Forward a Gmail message to new recipients, with an optional note above the quoted original: comment as plain text, htmlBody as HTML. Name each attachment to send along in `attachments`, as read_email lists it; the others are noted in the body by name. Returns the sent message id as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string | ✅ | The Gmail message id to forward. _(minLength=1)_ |
| `to` | string \| string[] | ✅ | Recipient(s), comma-separated ("a@x.com, b@y.com"). |
| `cc` | string \| string[] |  | Cc recipient(s), comma-separated. |
| `bcc` | string \| string[] |  | Bcc recipient(s), comma-separated. |
| `comment` | string |  | Optional plain-text note placed above the quoted original. _(maxLength=1000000)_ |
| `htmlBody` | string |  | Optional HTML version of the note, placed above the quoted original in the message's HTML part. Without comment, its text is the plain-text note. _(maxLength=1000000)_ |
| `attachments` | string[] |  | Filenames of the original's attachments to send along, exactly as read_email lists them. A name that more than one attachment shares is refused. Omit to forward the text only. _(maxItems=100)_ |

## get_draft

Read one Gmail draft: envelope headers and the text body (same extraction as read_email). `draftId` comes from list_drafts or create_draft.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `draftId` | string | ✅ | The Gmail draft id. _(minLength=1)_ |
| `maxChars` | integer |  | Character cap on the body (default 50000, max 200000). _(minimum=1, maximum=200000)_ |
| `messageFormat` | string (enum) |  | What to return (default PLAIN_TEXT). PLAIN_TEXT: the envelope, the text body (HTML converted to text when there is no plain part) and attachment names. FULL_CONTENT: PLAIN_TEXT plus htmlBody, the HTML part as sent. MINIMAL: the envelope alone, no body. METADATA_ONLY: MINIMAL without subject and snippet. RAW: the RFC 822 source, capped by maxChars. Values: `MINIMAL`, `FULL_CONTENT`, `METADATA_ONLY`, `PLAIN_TEXT`, `RAW`. |

## get_me

Get the signed-in Gmail account's profile (email address, message totals). Useful to confirm which account is connected.

_No arguments._

## get_thread

Get a Gmail thread: every message in order with its envelope, text body (plain text preferred, HTML stripped to text otherwise) and attachment names. The bodies share the maxChars budget; read a message marked truncated with read_email. `threadId` comes from search_emails results. Each attachment includes its Gmail attachmentId; DownloadFile takes source.fileId as "<message id>/<attachmentId>".

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `threadId` | string | ✅ | The Gmail thread id. _(minLength=1)_ |
| `maxChars` | integer |  | Character budget shared by the message bodies (default 50000, max 200000). _(minimum=1, maximum=200000)_ |
| `messageFormat` | string (enum) |  | What to return (default PLAIN_TEXT). PLAIN_TEXT: the envelope, the text body (HTML converted to text when there is no plain part) and attachment names. FULL_CONTENT: PLAIN_TEXT plus htmlBody, the HTML part as sent. MINIMAL: the envelope alone, no body. METADATA_ONLY: MINIMAL without subject and snippet. RAW: the RFC 822 source, capped by maxChars. Values: `MINIMAL`, `FULL_CONTENT`, `METADATA_ONLY`, `PLAIN_TEXT`, `RAW`. |

## list_drafts

List the account's Gmail drafts, newest first, with each draft's envelope (to, subject, snippet). Returns draft ids for get_draft, update_draft, delete_draft and send_draft; pass `nextPageToken` back as pageToken for more.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `maxResults` | integer |  | Drafts per page (default 10, max 25). _(minimum=1, maximum=25)_ |
| `pageToken` | string |  | The `nextPageToken` from a previous response, verbatim. |
| `query` | string |  | Gmail search query to filter drafts (same grammar as search_emails). |

## list_filters

List the Gmail account's filters: each filter's id, its matching criteria (from, to, subject, query, negatedQuery, hasAttachment, size) and the action applied to matching mail (labels added or removed). Pass nextPageToken back as pageToken for more. Returns Gmail JSON; {} means no filters.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `pageSize` | integer |  | Filters per page (default 20, max 50). _(minimum=1, maximum=50)_ |
| `pageToken` | string |  | nextPageToken from the previous list_filters call. _(pattern=^\d+$)_ |

## list_labels

List the Gmail account's labels (system and user) with their ids, for search_emails labelIds filters. Returns raw Gmail JSON.

_No arguments._

## list_send_as

List the addresses this Gmail account can send from: its own address and its send-as aliases. Entries with isPrimary true or verificationStatus "accepted" can be passed as `from` to create_draft or send_email. Returns raw Gmail JSON.

_No arguments._

## mark_email_spam

Mark Gmail mail as spam: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). Adds SPAM and removes INBOX. For bulk changes, pass the message ids from search_emails as messageIds in one call instead of one call per message. Returns the updated labels as JSON (thread targets return the id alone; messageIds returns how many messages were changed).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string |  | Message to act on. |
| `threadId` | string |  | Thread to act on (every message in it). |
| `messageIds` | string[] |  | Many messages to act on in one call: up to 1000 message ids. _(minItems=1, maxItems=1000)_ |

## read_email

Read one Gmail message: envelope headers, the text body (plain text preferred, HTML stripped to text otherwise), and the names of any attachments. Attachment bytes are not returned; use download_file where available. `messageId` comes from search_emails or a thread. Each attachment includes its Gmail attachmentId; DownloadFile takes source.fileId as "<message id>/<attachmentId>".

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string | ✅ | The Gmail message id. _(minLength=1)_ |
| `maxChars` | integer |  | Character cap on the body (default 50000, max 200000). _(minimum=1, maximum=200000)_ |
| `messageFormat` | string (enum) |  | What to return (default PLAIN_TEXT). PLAIN_TEXT: the envelope, the text body (HTML converted to text when there is no plain part) and attachment names. FULL_CONTENT: PLAIN_TEXT plus htmlBody, the HTML part as sent. MINIMAL: the envelope alone, no body. METADATA_ONLY: MINIMAL without subject and snippet. RAW: the RFC 822 source, capped by maxChars. Values: `MINIMAL`, `FULL_CONTENT`, `METADATA_ONLY`, `PLAIN_TEXT`, `RAW`. |

## search_emails

Search Gmail with Gmail's own query grammar (e.g. "from:alice@example.com is:unread newer_than:7d", "subject:invoice has:attachment"). Returns each match's envelope (from, to, subject, date, labels, snippet); pass `nextPageToken` back as pageToken for more. Use read_email for a message's content. For bulk changes, set idsOnly to list just message and thread ids, then pass them as messageIds to update_email_labels, trash_email or mark_email_spam in one call.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | Gmail search query. Omit to list the most recent messages. |
| `labelIds` | string[] |  | Restrict to these label ids (e.g. ["INBOX"], ["SENT"]). |
| `maxResults` | integer |  | Messages per page (default 20, max 25; with idsOnly, default 100, max 500). _(minimum=1, maximum=500)_ |
| `pageToken` | string |  | The `nextPageToken` from a previous response, verbatim. |
| `includeSpamTrash` | boolean |  | Also search spam and trash (default false). |
| `idsOnly` | boolean |  | Return only message and thread ids, without envelopes (default false). |

## send_draft

Send an existing Gmail draft by its draft id (from create_draft or list_drafts). The draft's content is sent as-is; the draft disappears once sent, so a repeat send of the same id fails naturally. Returns the sent message id as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `draftId` | string | ✅ | The draft id to send. |

## send_email

Send a Gmail message (plain text, with an optional HTML alternative and attached files) immediately, without a draft step. Pass replyToMessageId to send a reply in that message's thread with correct threading headers; a reply names its recipients like a new email, in to and cc; set replyAll to have a reply that is not to everyone on the original refused. Prefer create_draft when the user should review before sending. Returns the sent message id as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `to` | string \| string[] |  | Recipient(s), comma-separated ("a@x.com, b@y.com"). Required, replies included: a reply goes to the original's Reply-To, else its From, as read_email shows them. |
| `cc` | string \| string[] |  | Cc recipient(s), comma-separated. |
| `bcc` | string \| string[] |  | Bcc recipient(s), comma-separated. |
| `subject` | string |  | Subject line. For replies the original message's subject is reused (Re:-prefixed) so Gmail threads the message; this value is the fallback when the original has no subject. _(default=)_ |
| `body` | string |  | Plain-text message body. Write each paragraph as one line with a blank line between paragraphs; never hard-wrap it to a column width. _(default=, maxLength=1000000)_ |
| `htmlBody` | string |  | Optional HTML version of the same message. When set, the message is sent as multipart/alternative with `body` as its plain-text part and this as its HTML part, both passed through unchanged. _(maxLength=1000000)_ |
| `replyToMessageId` | string |  | Send a reply to this Gmail message id, threaded correctly. When every recipient was already on that message, the reply quotes it below the body, as Gmail's reply does, so leave it out of body. |
| `from` | string |  | Send from this address. Must be the account's own address or one of its verified send-as aliases (see list_send_as). Omit to use the account's default. |
| `replyAll` | boolean |  | With replyToMessageId: a reply to everyone on the original, who must all be in to and cc: to its Reply-To, else its From, and cc its other To and Cc recipients, leaving out this account's own addresses. A call whose to and cc are not exactly those is refused, sending nothing, with the recipients to pass. |
| `attachments` | object[] |  | Files to attach, at most 25 MB together. For a larger file, put a Google Drive link in the body instead. _(maxItems=100)_ |
| `attachments[].content` | string | ✅ | The file's bytes, base64-encoded. _(minLength=1, pattern=^[A-Za-z0-9+/_=\s-]*$)_ |
| `attachments[].filename` | string |  | The name recipients see, e.g. "invoice.pdf". _(minLength=1, maxLength=255)_ |
| `attachments[].mimeType` | string |  | The file's MIME type, e.g. "application/pdf" (default "application/octet-stream"). _(pattern=^[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*\/[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*$)_ |
| `attachments[].inline` | boolean |  | Show this image in the HTML body where htmlBody has <img src="cid:FILENAME"> (a signature logo, for example) instead of listing it as a file. |
| `includeQuote` | boolean |  | Quote the original under a reply. Omit or true to quote it, as Gmail's reply does. Pass false to reply without the quote. |

## trash_email

Move Gmail mail to the trash: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). For bulk changes, pass the message ids from search_emails as messageIds in one call instead of one call per message. Gmail purges trashed mail after ~30 days; untrash_email reverses it before then. Returns the updated labels as JSON (thread targets return the id alone; messageIds returns how many messages were changed).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string |  | Message to act on. |
| `threadId` | string |  | Thread to act on (every message in it). |
| `messageIds` | string[] |  | Many messages to act on in one call: up to 1000 message ids. _(minItems=1, maxItems=1000)_ |

## unmark_email_spam

Unmark Gmail mail as spam: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). Removes SPAM and restores INBOX. For bulk changes, pass the message ids from search_emails as messageIds in one call instead of one call per message. Returns the updated labels as JSON (thread targets return the id alone; messageIds returns how many messages were changed).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string |  | Message to act on. |
| `threadId` | string |  | Thread to act on (every message in it). |
| `messageIds` | string[] |  | Many messages to act on in one call: up to 1000 message ids. _(minItems=1, maxItems=1000)_ |

## untrash_email

Restore Gmail mail from the trash: one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). For bulk changes, pass the message ids from search_emails as messageIds in one call instead of one call per message. Returns the updated labels as JSON (thread targets return the id alone; messageIds returns how many messages were changed).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string |  | Message to act on. |
| `threadId` | string |  | Thread to act on (every message in it). |
| `messageIds` | string[] |  | Many messages to act on in one call: up to 1000 message ids. _(minItems=1, maxItems=1000)_ |

## update_draft

Edit a Gmail draft (plain text with an optional HTML alternative and attached files). Omitted fields keep the draft's current value; pass an empty string to clear cc or bcc. Gmail rebuilds the draft whole, so files already attached to it are dropped and listed as droppedAttachments; pass the ones to keep again in attachments. The draft keeps its thread unless replyToMessageId re-threads it. Returns the draft id as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `draftId` | string | ✅ | The draft id to update. _(minLength=1)_ |
| `to` | string \| string[] |  | Recipient(s), comma-separated ("a@x.com, b@y.com"). |
| `cc` | string \| string[] |  | Cc recipient(s), comma-separated. |
| `bcc` | string \| string[] |  | Bcc recipient(s), comma-separated. |
| `subject` | string |  | Subject line (see create_draft for reply subject rules). |
| `body` | string |  | Plain-text message body. With only htmlBody given, it is the HTML as text. Write each paragraph as one line with a blank line between paragraphs; never hard-wrap it to a column width. _(maxLength=1000000)_ |
| `htmlBody` | string |  | Optional HTML version of the same message. When set, the message is sent as multipart/alternative with `body` as its plain-text part and this as its HTML part, both passed through unchanged. _(maxLength=1000000)_ |
| `replyToMessageId` | string |  | Re-thread the draft as a reply to this Gmail message id. |
| `from` | string |  | Send from this address: the account's own address or a verified send-as alias (see list_send_as). Omit to keep the draft's current sender. |
| `attachments` | object[] |  | Files to attach, at most 25 MB together. For a larger file, put a Google Drive link in the body instead. _(maxItems=100)_ |
| `attachments[].content` | string | ✅ | The file's bytes, base64-encoded. _(minLength=1, pattern=^[A-Za-z0-9+/_=\s-]*$)_ |
| `attachments[].filename` | string |  | The name recipients see, e.g. "invoice.pdf". _(minLength=1, maxLength=255)_ |
| `attachments[].mimeType` | string |  | The file's MIME type, e.g. "application/pdf" (default "application/octet-stream"). _(pattern=^[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*\/[A-Za-z0-9][A-Za-z0-9!#$&^_.+-]*$)_ |
| `attachments[].inline` | boolean |  | Show this image in the HTML body where htmlBody has <img src="cid:FILENAME"> (a signature logo, for example) instead of listing it as a file. |

## update_email_labels

Add and/or remove Gmail labels on one message, one whole thread or many messages (pass exactly one of messageId, threadId or messageIds). For bulk changes, pass the message ids from search_emails as messageIds in one call instead of one call per message. Label ids come from list_labels; UNREAD, STARRED, IMPORTANT and user labels are all valid. TRASH and SPAM are refused here. For a message, returns the updated label ids as JSON; for a thread, returns the thread id (per-message label state via get_thread); for messageIds, returns how many messages were changed.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `messageId` | string |  | Message to relabel. |
| `threadId` | string |  | Thread to relabel (every message in it). |
| `messageIds` | string[] |  | Many messages to act on in one call: up to 1000 message ids. _(minItems=1, maxItems=1000)_ |
| `addLabelIds` | string[] |  | Label ids to add. _(maxItems=100)_ |
| `removeLabelIds` | string[] |  | Label ids to remove. _(maxItems=100)_ |

## update_label

Update a Gmail user label's name, visibility, or color by label id (a patch: omitted fields keep their values; system labels like INBOX cannot be updated). Returns the updated label as JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `labelId` | string | ✅ | The label id, from list_labels. _(minLength=1)_ |
| `name` | string |  | New label name. _(minLength=1, maxLength=225)_ |
| `labelListVisibility` | string (enum) |  | Sidebar visibility (default labelShow). Values: `labelShow`, `labelShowIfUnread`, `labelHide`. |
| `messageListVisibility` | string (enum) |  | Message-list visibility (default show). Values: `show`, `hide`. |
| `textColor` | string |  | Label text color as hex; must be from Gmail's fixed palette, set together with backgroundColor. |
| `backgroundColor` | string |  | Label background color as hex; must be from Gmail's fixed palette, set together with textColor. |
| `colorPreset` | string (enum) |  | Label color from Gmail's preset tiles. textColor and backgroundColor, when set, win over it. Values: `LABEL_COLOR_PRESET_UNSPECIFIED`, `LABEL_COLOR_PRESET_BLACK`, `LABEL_COLOR_PRESET_DARK_GRAY`, `LABEL_COLOR_PRESET_GRAY`, `LABEL_COLOR_PRESET_LIGHT_GRAY`, `LABEL_COLOR_PRESET_WHITE`, `LABEL_COLOR_PRESET_RED`, `LABEL_COLOR_PRESET_ORANGE`, `LABEL_COLOR_PRESET_YELLOW`, `LABEL_COLOR_PRESET_GREEN`, `LABEL_COLOR_PRESET_MINT`, `LABEL_COLOR_PRESET_TEAL`, `LABEL_COLOR_PRESET_BLUE`, `LABEL_COLOR_PRESET_PURPLE`, `LABEL_COLOR_PRESET_PINK`, `LABEL_COLOR_PRESET_DARK_RED`, `LABEL_COLOR_PRESET_DARK_ORANGE`, `LABEL_COLOR_PRESET_DARK_GREEN`, `LABEL_COLOR_PRESET_DARK_BLUE`, `LABEL_COLOR_PRESET_DARK_PURPLE`, `LABEL_COLOR_PRESET_DARK_PINK`, `LABEL_COLOR_PRESET_BROWN`. |
