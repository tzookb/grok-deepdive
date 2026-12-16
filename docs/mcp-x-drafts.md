# `x-drafts` (mcp)

**2 tools**

| Tool | Summary |
|---|---|
| [`discard_draft`](#discard_draft) | Discard the user's newest X draft card, a held X Chat message, a held create_posts post or a draft_post post, when they tell you to drop it. |
| [`draft_post`](#draft_post) | Show the user a draft public X post, or a public reply when reply_to_post_id is set, in this chat to review before it goes out, shown as text without buttons. |

## discard_draft

Discard the user's newest X draft card, a held X Chat message, a held create_posts post or a draft_post post, when they tell you to drop it. After a press on a card's Discard button it discards that card's draft. Nothing is sent, posted or deleted on X. The result gives a card id to list in SendToUser cards that shows it was discarded.

_No arguments._

## draft_post

Show the user a draft public X post, or a public reply when reply_to_post_id is set, in this chat to review before it goes out, shown as text without buttons. Never use it for a message to a person: that is a DM (X Chat), which goes through the X connection's send_chat_message. Use it only when the X connection has no create_posts. Nothing is posted from here. The result gives the card's id to list in SendToUser cards and the x.com link to give them right away, which opens it in X ready to send.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `text` | string | ✅ | The post's text, as it would be posted. |
| `reply_to_post_id` | string |  | For a reply: the id of the post being replied to. |
