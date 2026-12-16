# `user-X` (mcp)

**90 tools**

| Tool | Summary |
|---|---|
| [`accept_chat_message_request`](#accept_chat_message_request) | Accepts the other user's pending message request in a 1:1 Chat conversation, which moves to the authenticated user's inbox. |
| [`add_chat_moderator`](#add_chat_moderator) | Adds a moderator to the authenticated broadcaster's persistent list and returns the updated moderator user IDs. |
| [`add_conversation_keys`](#add_conversation_keys) | Adds (initializes or rotates) the encryption keys for a Chat conversation. |
| [`add_lists_member`](#add_lists_member) | Adds a User to a specific List by its ID. |
| [`archive_chat_conversation`](#archive_chat_conversation) | Archives a Chat conversation for the authenticated user only. |
| [`article_create_draft`](#article_create_draft) | Creates a new Article draft that can later be published. |
| [`cancel_scheduled_call`](#cancel_scheduled_call) | Cancels a scheduled call the authenticated user organizes, and takes it off invitees' calendars. |
| [`chat_media_download`](#chat_media_download) | Downloads encrypted media bytes from an XChat conversation. |
| [`chat_media_upload_append`](#chat_media_upload_append) | Appends media data to an XChat upload session. |
| [`chat_media_upload_finalize`](#chat_media_upload_finalize) | Finalizes an XChat media upload session. |
| [`chat_media_upload_initialize`](#chat_media_upload_initialize) | Initializes an XChat media upload session. |
| [`create_lists`](#create_lists) | Creates a new List for the authenticated user. |
| [`create_posts`](#create_posts) | Creates a new Post for the authenticated user, or edits an existing Post when edit_options are provided. |
| [`create_scheduled_broadcast`](#create_scheduled_broadcast) | Schedules a broadcast for the authenticated user on one of their sources: `source_id` is required. |
| [`create_source`](#create_source) | Creates a persistent RTMP/RTMPS ingest point for the authenticated user. |
| [`create_users_bookmark`](#create_users_bookmark) | Adds one or more Posts to the authenticated user's Bookmarks. |
| [`create_users_bookmark_folder`](#create_users_bookmark_folder) | Creates a new Bookmark folder for the authenticated user. |
| [`delete_scheduled_broadcast`](#delete_scheduled_broadcast) | Deletes a scheduled broadcast by its alphanumeric broadcast id. |
| [`delete_source`](#delete_source) | Deletes one of the authenticated user's stream sources. |
| [`delete_users_bookmark`](#delete_users_bookmark) | Removes a Post from the authenticated user's Bookmarks by its ID. |
| [`follow_list`](#follow_list) | Causes the authenticated user to follow a specific List by its ID. |
| [`get_broadcast`](#get_broadcast) | Returns a broadcast owned by the authenticated user. |
| [`get_broadcast_chat`](#get_broadcast_chat) | Returns newest-first chat messages for a broadcast owned by the authenticated user. |
| [`get_chat_conversation`](#get_chat_conversation) | Returns metadata for a Chat conversation including type, muted status, group details, and your unread state. |
| [`get_chat_conversation_events`](#get_chat_conversation_events) | Retrieves the events of a specific Chat conversation, newest first, with pagination support: messages, key changes, group changes, and read receipts. |
| [`get_chat_conversations`](#get_chat_conversations) | Retrieves a list of Chat conversations for the authenticated user's inbox, newest first: the most recently active conversation comes first. |
| [`get_chat_message_request`](#get_chat_message_request) | Retrieves the message request state of a 1:1 Chat conversation and its newest message events. |
| [`get_chat_message_requests`](#get_chat_message_requests) | Retrieves the authenticated user's pending Chat message requests from one inbox. |
| [`get_chat_moderators`](#get_chat_moderators) | Returns the authenticated broadcaster's persistent moderators as User resources. |
| [`get_communities_by_id`](#get_communities_by_id) | Retrieves details of a specific Community by its ID. |
| [`get_lists_by_id`](#get_lists_by_id) | Retrieves details of a specific List by its ID. |
| [`get_lists_followers`](#get_lists_followers) | Retrieves a list of Users who follow a specific List by its ID. |
| [`get_lists_members`](#get_lists_members) | Retrieves a list of Users who are members of a specific List by its ID. |
| [`get_lists_posts`](#get_lists_posts) | Retrieves a list of Posts associated with a specific List by its ID. |
| [`get_news`](#get_news) | Retrieves news story by its ID. |
| [`get_posts_liking_users`](#get_posts_liking_users) | Retrieves a list of Users who liked a specific Post by its ID. |
| [`get_scheduled_broadcast`](#get_scheduled_broadcast) | Returns a single scheduled broadcast by its alphanumeric broadcast id. |
| [`get_scheduled_call`](#get_scheduled_call) | Returns a scheduled call the authenticated user organizes or is invited to, at its occurrence running now or its next one within a year: its time, call, recurr… |
| [`get_source`](#get_source) | Returns one of the authenticated user's stream sources. |
| [`get_spaces_by_creator_ids`](#get_spaces_by_creator_ids) | Retrieves details of Spaces created by specified User IDs. |
| [`get_spaces_by_id`](#get_spaces_by_id) | Retrieves details of a specific Space by its ID. |
| [`get_spaces_by_ids`](#get_spaces_by_ids) | Retrieves details of multiple Spaces by their IDs. |
| [`get_spaces_posts`](#get_spaces_posts) | Retrieves a list of Posts shared in a specific Space by its ID. |
| [`get_usage_credits`](#get_usage_credits) | Returns the payer's developer-platform credit balance in USD. |
| [`get_users_blocking`](#get_users_blocking) | Returns the Users that the given User is blocking. |
| [`get_users_bookmark_folders`](#get_users_bookmark_folders) | Retrieves a list of Bookmark folders created by the authenticated user. |
| [`get_users_bookmarks`](#get_users_bookmarks) | Retrieves a list of Posts bookmarked by the authenticated user. |
| [`get_users_bookmarks_by_folder_id`](#get_users_bookmarks_by_folder_id) | Retrieves Posts in a specific Bookmark folder by its ID for the authenticated user. |
| [`get_users_followed_lists`](#get_users_followed_lists) | Retrieves a list of Lists followed by a specific User by their ID. |
| [`get_users_liked_posts`](#get_users_liked_posts) | Retrieves a list of Posts liked by a specific User by their ID. |
| [`get_users_list_memberships`](#get_users_list_memberships) | Retrieves a list of Lists that a specific User is a member of by their ID. |
| [`get_users_me`](#get_users_me) | Retrieves details of the authenticated user. |
| [`get_users_me_followers`](#get_users_me_followers) | Returns the Users who follow the authenticated user. |
| [`get_users_me_following`](#get_users_me_following) | Returns the Users the authenticated user follows. |
| [`get_users_owned_lists`](#get_users_owned_lists) | Retrieves a list of Lists owned by a specific User by their ID. |
| [`get_users_pinned_lists`](#get_users_pinned_lists) | Retrieves a list of Lists pinned by the authenticated user. |
| [`get_users_public_key`](#get_users_public_key) | Returns a user's registered public keys for X Chat encryption. |
| [`get_users_public_keys`](#get_users_public_keys) | Returns the public keys that up to 100 users registered for X Chat encryption, looked up by numeric user ID. |
| [`get_users_timeline`](#get_users_timeline) | Retrieves a reverse chronological list of Posts in the authenticated user's Timeline. |
| [`go_live_scheduled_broadcast`](#go_live_scheduled_broadcast) | Publishes a schedule that was created or updated with `manual_publish: true`. |
| [`list_broadcasts`](#list_broadcasts) | Returns the authenticated user's live-video broadcasts, or selected owned broadcasts when ids are provided. |
| [`list_live_categories`](#list_live_categories) | Returns the live categories a host can pick when going live, in display order. |
| [`list_scheduled_broadcasts`](#list_scheduled_broadcasts) | Returns scheduled broadcasts owned by the authenticated user. |
| [`list_scheduled_calls`](#list_scheduled_calls) | Returns the X calls on the authenticated user's calendar, earliest first: events on their X Calls calendar, and events on the Microsoft Outlook calendars they … |
| [`list_sources`](#list_sources) | Returns the authenticated user's RTMP/RTMPS stream sources. |
| [`mark_chat_conversation_read`](#mark_chat_conversation_read) | Marks a specific Chat conversation as read on behalf of the authenticated user. |
| [`mark_chat_conversation_unread`](#mark_chat_conversation_unread) | Marks a specific Chat conversation as unread on behalf of the authenticated user. |
| [`media_upload`](#media_upload) | Uploads a media file in one request and returns its id. |
| [`mute_chat_user`](#mute_chat_user) | Prevents a user from posting messages in all of a broadcaster's chats. |
| [`pin_list`](#pin_list) | Causes the authenticated user to pin a specific List by its ID. |
| [`remove_chat_moderator`](#remove_chat_moderator) | Removes a moderator from the authenticated broadcaster's persistent list and returns the updated moderator user IDs. |
| [`remove_lists_member_by_user_id`](#remove_lists_member_by_user_id) | Removes a User from a List by their ID. |
| [`respond_to_scheduled_call`](#respond_to_scheduled_call) | Accepts, declines or tentatively accepts an invitation to a scheduled call for the authenticated user. |
| [`schedule_call`](#schedule_call) | Puts an X call on the authenticated user's X Calls calendar, with them as its organizer, and invites people to it. |
| [`search_communities`](#search_communities) | Retrieves a list of Communities matching the specified search query. |
| [`search_spaces`](#search_spaces) | Retrieves a list of Spaces matching the specified search query. |
| [`search_users`](#search_users) | Retrieves a list of Users matching a search query. |
| [`send_chat_message`](#send_chat_message) | Sends a message or reaction to a Chat conversation, which you can find with `participant_query` on Get Chat Conversations. |
| [`send_chat_typing_indicator`](#send_chat_typing_indicator) | Sends a typing indicator to a specific Chat conversation on behalf of the authenticated user. |
| [`unarchive_chat_conversation`](#unarchive_chat_conversation) | Unarchives a Chat conversation for the authenticated user only. |
| [`unfollow_list`](#unfollow_list) | Causes the authenticated user to unfollow a List by its ID. |
| [`unmute_chat_user`](#unmute_chat_user) | Allows a muted user to post messages in a broadcaster's chats again. |
| [`unpin_list`](#unpin_list) | Causes the authenticated user to unpin a List by its ID. |
| [`update_broadcast`](#update_broadcast) | Changes the title, chat option or live category of one of the authenticated user's broadcasts and returns the broadcast. |
| [`update_lists`](#update_lists) | Updates the details of a specific List owned by the authenticated user by its ID. |
| [`update_scheduled_broadcast`](#update_scheduled_broadcast) | Updates a scheduled broadcast before it starts. |
| [`update_scheduled_call`](#update_scheduled_call) | Moves, renames or re-invites a scheduled call the authenticated user organizes. |
| [`update_source`](#update_source) | Renames one of the authenticated user's stream sources. |
| [`users_id_block`](#users_id_block) | Causes the source User to block the target User. |
| [`users_id_unblock`](#users_id_unblock) | Causes the source User to unblock the target User. |

## accept_chat_message_request

Accepts the other user's pending message request in a 1:1 Chat conversation, which moves to the authenticated user's inbox. Without a pending request, including after a successful accept, the response is 404. Replying to a request does not accept it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | The other user's ID, or both user IDs joined by a hyphen. |

## add_chat_moderator

Adds a moderator to the authenticated broadcaster's persistent list and returns the updated moderator user IDs. The list applies to all current and future broadcast chats.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `user_id` | string | ✅ | The user to appoint as a moderator. |

## add_conversation_keys

Adds (initializes or rotates) the encryption keys for a Chat conversation. Call this before sending messages in a new 1:1 conversation, and again with a newer key version to rotate the conversation key. For 1:1 conversations, provide the recipient's user ID as the conversation id; the server constructs the canonical conversation ID from the authenticated user and recipient. The request body must contain the conversation key version and participant keys (the conversation key encrypted for each participant using their public key). For 1:1 non-self conversations, a connected app signing on behalf of the user supplies action_signatures[].message_event_signature.third_party_app_signature with all top-level signature fields omitted.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action_signatures` | object[] |  | Signatures for this action, forwarded in the order they are sent. |
| `action_signatures[].encoded_message_event_detail` | string | ✅ | Base64-encoded Thrift MessageEventDetail for the signed action. |
| `action_signatures[].message_event_signature` | object | ✅ | Message event signature supplied with an action signature. Provide either the top-level signature... |
| `action_signatures[].message_event_signature.message_signing_key_info_list` | object[] |  | List of signing key information for message verification. |
| `action_signatures[].message_event_signature.public_key_version` | string |  | The version of the public key used for signing. |
| `action_signatures[].message_event_signature.signature` | string |  | The signature of the message event. |
| `action_signatures[].message_event_signature.signature_version` | string |  | The version of the signature algorithm. |
| `action_signatures[].message_event_signature.signing_public_key` | string |  | The public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature` | object |  | Signature produced by a connected app signing on behalf of the user. When present, all top-level ... |
| `action_signatures[].message_event_signature.third_party_app_signature.client_application_id` | string |  | Optional client application ID of the connected app; when provided, it must match the calling app. |
| `action_signatures[].message_event_signature.third_party_app_signature.owner_user_id` | string |  | Optional user ID of the account that owns the connected app; when provided, it must match the app... |
| `action_signatures[].message_event_signature.third_party_app_signature.public_key_version` | string | ✅ | The version of the connected app's public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature` | string | ✅ | Base64-encoded signature produced by the connected app. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature_version` | string | ✅ | The version of the signature algorithm. |
| `action_signatures[].message_id` | string | ✅ | Client-generated ID of the message being signed. |
| `action_signatures[].signature_payload` | string |  | Payload string the client signed; used only in server-side failure logs. |
| `base64_encoded_key_rotation` | string |  | Base64-encoded key rotation payload for ratchet tree key management. |
| `connected_app_conversation_keys` | object[] |  | Encrypted conversation keys for connected apps. |
| `connected_app_conversation_keys[].encrypted_conversation_key` | string | ✅ | Conversation key encrypted with this connected app's public key. |
| `connected_app_conversation_keys[].public_key_version` | string | ✅ | Version of the connected app's public key used for encryption. |
| `connected_app_conversation_keys[].user_id` | string | ✅ | Owner user ID of the connected app. |
| `conversation_key_version` | string | ✅ | Version of the conversation encryption key (typically a timestamp in milliseconds). |
| `conversation_participant_keys` | object[] | ✅ | Encrypted conversation keys for each participant. |
| `conversation_participant_keys[].encrypted_conversation_key` | string | ✅ | Conversation key encrypted with this participant's public key. |
| `conversation_participant_keys[].public_key_version` | string | ✅ | Version of the participant's public key used for encryption. |
| `conversation_participant_keys[].user_id` | string | ✅ | Participant user ID. |
| `id` | string | ✅ |  |

## add_lists_member

Adds a User to a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `user_id` | string | ✅ |  |

## archive_chat_conversation

Archives a Chat conversation for the authenticated user only. Archiving an archived conversation changes nothing. Works for group and 1:1 conversations. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient. For 1:1 non-self conversations, a connected app signing on behalf of the user supplies action_signatures[].message_event_signature.third_party_app_signature with all top-level signature fields omitted.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action_signatures` | object[] |  | Signatures for this action, forwarded in the order they are sent. |
| `action_signatures[].encoded_message_event_detail` | string | ✅ | Base64-encoded Thrift MessageEventDetail for the signed action. |
| `action_signatures[].message_event_signature` | object | ✅ | Message event signature supplied with an action signature. Provide either the top-level signature... |
| `action_signatures[].message_event_signature.message_signing_key_info_list` | object[] |  | List of signing key information for message verification. |
| `action_signatures[].message_event_signature.public_key_version` | string |  | The version of the public key used for signing. |
| `action_signatures[].message_event_signature.signature` | string |  | The signature of the message event. |
| `action_signatures[].message_event_signature.signature_version` | string |  | The version of the signature algorithm. |
| `action_signatures[].message_event_signature.signing_public_key` | string |  | The public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature` | object |  | Signature produced by a connected app signing on behalf of the user. When present, all top-level ... |
| `action_signatures[].message_event_signature.third_party_app_signature.client_application_id` | string |  | Optional client application ID of the connected app; when provided, it must match the calling app. |
| `action_signatures[].message_event_signature.third_party_app_signature.owner_user_id` | string |  | Optional user ID of the account that owns the connected app; when provided, it must match the app... |
| `action_signatures[].message_event_signature.third_party_app_signature.public_key_version` | string | ✅ | The version of the connected app's public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature` | string | ✅ | Base64-encoded signature produced by the connected app. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature_version` | string | ✅ | The version of the signature algorithm. |
| `action_signatures[].message_id` | string | ✅ | Client-generated ID of the message being signed. |
| `action_signatures[].signature_payload` | string |  | Payload string the client signed; used only in server-side failure logs. |
| `id` | string | ✅ | The ID of the conversation: a group ID starting with `g`, the other user's ID for a 1:1 conversat... |

## article_create_draft

Creates a new Article draft that can later be published.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content_state` | object | ✅ | DraftJS content state representing the article body. Special formatting (markdown/code/tables, di... |
| `content_state.blocks` | object[] | ✅ | The text blocks that make up the article body. |
| `content_state.blocks[].data` | object |  | Block-level metadata for mentions, hashtags, cashtags, and URLs. |
| `content_state.blocks[].data.cashtags` | any[] |  | Cashtag spans in this block. |
| `content_state.blocks[].data.hashtags` | any[] |  | Hashtag spans in this block. |
| `content_state.blocks[].data.mentions` | any[] |  | Mention spans in this block. |
| `content_state.blocks[].data.urls` | any[] |  | URL spans in this block. |
| `content_state.blocks[].entity_ranges` | object[] |  | Entity references. Each item has offset, length and key, the entity's key as an integer (0 for "0"). |
| `content_state.blocks[].inline_style_ranges` | object[] |  | Inline styles. Each item has offset, length and style: bold, italic or strikethrough, in lowercase. |
| `content_state.blocks[].key` | string |  | Optional block key. |
| `content_state.blocks[].text` | string | ✅ | The text content of this block. For latex entities, this holds the LaTeX source; for divider/mark... |
| `content_state.blocks[].type` | string (enum) | ✅ | The block type. Articles have two heading levels, header-one and header-two. Use atomic for non-t... Values: `unstyled`, `header-one`, `header-two`, `unordered-list-item`, `ordered-list-item`, `blockquote`, `atomic`. |
| `content_state.entities` | object[] | ✅ | Non-text entities referenced by blocks (links, embedded posts, images, emoji, markdown/code/table... |
| `content_state.entities[].key` | string | ✅ | The entity's key, a string such as "0". entity_ranges refer to it as an integer. |
| `content_state.entities[].value` | object | ✅ |  |
| `content_state.entities[].value.data` | object | ✅ | Fields: post_id (post), url (link), media_items (image), markdown (markdown), entity_key (emoji).... |
| `content_state.entities[].value.mutability` | string (enum) | ✅ | Whether the entity can be edited. Recommended: immutable for post, image, divider, latex; mutable... Values: `immutable`, `mutable`, `segmented`. |
| `content_state.entities[].value.type` | string (enum) | ✅ | The entity type. markdown carries code blocks, GFM tables, and other Markdown; emoji maps to back... Values: `post`, `link`, `image`, `emoji`, `markdown`, `divider`, `latex`. |
| `cover_media` | object |  | Optional cover media for the Article. |
| `cover_media.media_category` | string | ✅ | The media category (e.g. tweet_image). |
| `cover_media.media_id` | string | ✅ | The media ID from the media upload endpoint. |
| `title` | string | ✅ | The title of the Article. |

## cancel_scheduled_call

Cancels a scheduled call the authenticated user organizes, and takes it off invitees' calendars. For a recurring call, scope and occurrence_start_time pick the occurrences: all of them (the default), one, or one and every one after it. Cancelling what is already cancelled succeeds.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `notify_invitees` | boolean |  | Whether invitees get an email about it. Defaults to true. |
| `occurrence_start_time` | string |  | Start of the occurrence that scope this or this_and_following refers to (RFC 3339). |
| `scope` | string (enum) |  | Which occurrences: all (the default without occurrence_start_time), this (the default with it), o... Values: `all`, `this`, `this_and_following`. |

## chat_media_download

Downloads encrypted media bytes from an XChat conversation. The response body contains raw binary bytes. A media item too large to return in one response fails with a 413 problem of type `https://api.x.com/2/problems/response-too-large`, and a retry fails the same way. Returns JSON with the response bytes base64-encoded in `data`, plus `content_type` and `size_bytes`. A response over 16 MiB is not returned: the call fails with a 413 `response-too-large` problem. Needs the OAuth2 scope `media`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `media_hash_key` | string | ✅ |  |

## chat_media_upload_append

Appends media data to an XChat upload session. Needs the OAuth2 scope `media`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `conversation_id` | string | ✅ | The XChat conversation the upload belongs to. |
| `id` | string | ✅ |  |
| `media` | string | ✅ | The media segment bytes: base64-encoded in JSON bodies, raw bytes in multipart bodies. |
| `media_hash_key` | string | ✅ | The media hash key returned by the initialize step. |
| `segment_index` | integer | ✅ | The index of this segment in the upload sequence. _(minimum=0, maximum=999)_ |

## chat_media_upload_finalize

Finalizes an XChat media upload session. Needs the OAuth2 scope `media`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `conversation_id` | string | ✅ | The XChat conversation the upload belongs to. |
| `id` | string | ✅ |  |
| `media_hash_key` | string | ✅ | The media hash key returned by the initialize step. |
| `message_id` | string |  | Optional message identifier associated with the upload. |
| `num_parts` | string | ✅ | Total number of uploaded parts, as a numeric string. |
| `ttl_msec` | string |  | Optional TTL for the media in milliseconds, as a numeric string. |

## chat_media_upload_initialize

Initializes an XChat media upload session. Needs the OAuth2 scope `media`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `conversation_id` | string | ✅ | The XChat conversation the upload belongs to. |
| `total_bytes` | integer | ✅ | Total size of the media upload in bytes. _(minimum=0)_ |

## create_lists

Creates a new List for the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string |  | Description of the List (up to 100 characters). |
| `name` | string | ✅ | Name of the List (1-25 characters). |
| `private` | boolean |  | Whether the List is private. |

## create_posts

Creates a new Post for the authenticated user, or edits an existing Post when edit_options are provided. Media in media.media_ids is attached in the order given; get the ids by uploading each image with Upload Media, or a video with Initialize Media Upload. Supports paid partnership disclosure via the paid_partnership field. To share a clip of another Post's video, set clip to that Post's id and a range of 5 to 60 seconds.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `card_uri` | string |  | Card URI parameter. |
| `clip` | object |  | Clip of another Post's video to share. Cannot be combined with media, a poll, a card, a quoted Po... |
| `clip.end_seconds` | integer | ✅ | Second of the video at which the clip ends. A clip is 5 to 60 seconds long and at most 30% of the... _(minimum=1)_ |
| `clip.post_id` | string | ✅ | The ID of the Post whose video is clipped. The Post must have exactly one video, longer than 2 mi... |
| `clip.start_seconds` | integer | ✅ | Second of the video at which the clip starts. _(minimum=0)_ |
| `community_id` | string |  | Community to post the tweet to. |
| `direct_message_deep_link` | string |  | Direct message deep link. |
| `edit_options` | object |  | Edit an existing tweet rather than creating a new one. |
| `edit_options.previous_post_id` | string | ✅ | The ID of the Post being edited. |
| `for_super_followers_only` | boolean |  | Restrict tweet to super followers. |
| `geo` | object |  | Geo location for the tweet. |
| `geo.place_id` | string | ✅ | Place ID for geo tagging. |
| `made_with_ai` | boolean |  | Disclose that the tweet contains AI-generated media. |
| `media` | object |  | Media attachments. |
| `media.call_to_actions` | object |  | Call-to-action button rendered on the media entity. |
| `media.call_to_actions.app_install` | object |  | App Install CTA. At least one store id should be provided. |
| `media.call_to_actions.app_install.app_store_id` | string |  | Apple App Store iPhone app id. |
| `media.call_to_actions.app_install.ipad_app_store_id` | string |  | Apple App Store iPad app id. |
| `media.call_to_actions.app_install.play_store_id` | string |  | Google Play Store app id. |
| `media.call_to_actions.visit_site` | object |  | Visit Site CTA. |
| `media.call_to_actions.visit_site.url` | string | ✅ | HTTPS URL the CTA links to. |
| `media.call_to_actions.watch_now` | object |  | Watch Now CTA. |
| `media.call_to_actions.watch_now.url` | string | ✅ | HTTPS URL the CTA links to. |
| `media.description` | string |  | Description for the media, rendered on the Post card for video and Amplify content. |
| `media.embeddable` | boolean |  | When true, the media's asset URLs do not expire and external syndicated playback is allowed. |
| `media.media_ids` | string[] | ✅ | Media IDs to attach to the Post, in the order given. _(minItems=1, maxItems=20)_ |
| `media.preview_media_id` | string |  | Media id whose asset is used as the preview image. |
| `media.tagged_user_ids` | string[] |  | User IDs tagged in the media. _(maxItems=10)_ |
| `media.title` | string |  | Title for the media, rendered on the Post card for video and Amplify content. |
| `nullcast` | boolean |  | If true, the tweet is not shown in the public timeline. |
| `paid_partnership` | boolean |  | Disclose that the tweet is a paid partnership. |
| `poll` | object |  | Poll configuration. |
| `poll.duration_minutes` | integer | ✅ | Duration of the poll in minutes. _(minimum=5, maximum=10080)_ |
| `poll.options` | string[] | ✅ | Poll options (2-4 choices, 1-25 characters each). _(minItems=2, maxItems=4)_ |
| `poll.reply_settings` | string (enum) |  | Who can reply to the poll Tweet. Accepted for compatibility; it carries no backend argument and i... Values: `following`, `mentionedUsers`, `subscribers`, `verified`. |
| `quote_tweet_id` | string |  | Tweet ID to quote. |
| `reply` | object |  | Tweet reply configuration. |
| `reply.auto_populate_reply_metadata` | boolean |  | If true, reply metadata is automatically populated. Accepted for compatibility; it carries no bac... |
| `reply.exclude_reply_user_ids` | string[] |  | User IDs to exclude from the reply thread. |
| `reply.in_reply_to_tweet_id` | string | ✅ | The ID of the tweet being replied to. |
| `reply_settings` | string (enum) |  | Who can reply to this tweet. Values: `following`, `mentionedUsers`, `subscribers`, `verified`. |
| `share_with_followers` | boolean |  | Share an exclusive (super-follower) tweet with all followers. |
| `text` | string |  | Text of the Post. Required unless media is provided. At most 280 characters unless the account ha... _(default=)_ |

## create_scheduled_broadcast

Schedules a broadcast for the authenticated user on one of their sources: `source_id` is required. Passing a stream key as `source_id` is deprecated and stops working when the /2/users/:id/sources and /2/users/:id/broadcasts routes reach end of life on January 1, 2027; pass the source's `id` from GET /2/sources instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `available_for_replay` | boolean |  | Enable replay. |
| `chat_option` | string |  | Who can chat (numeric string): `0` default, `1` chat off, `2` everyone, `3` verified accounts, `4... |
| `description` | string |  | Description. |
| `is_locked` | boolean |  | Lock the broadcast. |
| `live_category_id` | string |  | The live category the host picked, e.g. `gaming`. Ids come from GET /2/broadcasts/categories; an ... |
| `locale` | string |  | Locale. |
| `manual_publish` | boolean |  | If true, do not auto-publish at start; call POST .../live when ready. |
| `recurrence` | object |  | Deprecated: recurring schedules are being retired and requests that include `recurrence` will be ... |
| `recurrence.frequency` | string (enum) | ✅ | Recurrence frequency. Values: `Daily`, `Weekly`. |
| `recurrence.repeats` | string | ✅ | Number of repeats (numeric string). |
| `scheduled_end_ms` | string |  | Optional end time, ms since Unix epoch (decimal string). Omit for an open-ended broadcast. |
| `scheduled_start_ms` | string | ✅ | Start time, ms since Unix epoch (decimal string). |
| `source_id` | string | ✅ | Source to bind: a source's `id` from GET /2/sources. A stream key is also accepted but deprecated... |
| `telecast_id` | string |  | Deprecated: telecast associations are being retired and this field will be ignored. |
| `thumbnail_media_id` | string |  | Pre-live slate media id (numeric string). |
| `title` | string |  | Title / status text. |

## create_source

Creates a persistent RTMP/RTMPS ingest point for the authenticated user. Push an encoder to `rtmps_url` with the returned `stream_key`. This is the only response that includes the stream key; read it later with GET /2/sources/:id/stream_key.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `name` | string | ✅ | Label for the source. |
| `region` | string | ✅ | Ingest region, as returned by GET /2/region. us-west-1 and us-west-2 ingest in US West; us-east-1... |

## create_users_bookmark

Adds one or more Posts to the authenticated user's Bookmarks. Supply `tweet_id` for a single Post, or `tweet_ids` (at most 25) to bookmark several in one request. Optional `folder_id` applies to every Post in the request. Billing and rate limits still apply per HTTP request.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `folder_id` | string |  | Optional ID of the Bookmark folder to add the Post(s) to. When omitted, Posts are added to the us... |
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `tweet_id` | string |  | The ID of the Post to add to the user's Bookmarks. Mutually exclusive with `tweet_ids`. |
| `tweet_ids` | string[] |  | Post IDs to add to the user's Bookmarks. At most 25. Mutually exclusive with `tweet_id`. _(minItems=1, maxItems=25)_ |

## create_users_bookmark_folder

Creates a new Bookmark folder for the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `name` | string | ✅ | Name of the Bookmark folder (1-25 characters). |

## delete_scheduled_broadcast

Deletes a scheduled broadcast by its alphanumeric broadcast id.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `roll_forward` | boolean |  | Deprecated: recurring schedules are being retired and `true` will be rejected. |

## delete_source

Deletes one of the authenticated user's stream sources.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Source id (19 digits), from GET /2/sources. |

## delete_users_bookmark

Removes a Post from the authenticated user's Bookmarks by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `tweet_id` | string | ✅ |  |

## follow_list

Causes the authenticated user to follow a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `list_id` | string | ✅ |  |

## get_broadcast

Returns a broadcast owned by the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `broadcast.fields` | string (enum)[] |  | A comma separated list of Broadcast fields to display. _(minItems=1)_ |
| `id` | string | ✅ |  |

## get_broadcast_chat

Returns newest-first chat messages for a broadcast owned by the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `broadcast_chat_message.fields` | string (enum)[] |  | A comma separated list of BroadcastChatMessage fields to display. _(minItems=1)_ |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=200)_ |
| `pagination_token` | string |  | A 64-bit signed integer. |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_chat_conversation

Returns metadata for a Chat conversation including type, muted status, group details, and your unread state. For the unread state, request chat_conversation.fields=unread,last_read_event_id,newest_event_id: those fields give your read state, computed from your latest read receipt and the conversation's latest notifying message. Use chat_conversation.fields to select which fields are returned. Use expansions to hydrate member, admin, or participant user objects. Use user.fields to control which profile fields are returned for expanded users; in a 1:1 chat, user.fields=receives_your_chat on the participant says how you can message them: encrypted, unencrypted, or none.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_conversation.fields` | string (enum)[] |  | A comma separated list of ChatConversation fields to display. _(minItems=1)_ |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_chat_conversation_events

Retrieves the events of a specific Chat conversation, newest first, with pagination support: messages, key changes, group changes, and read receipts. Events with an id above the conversation's last_read_event_id are unread: they come after the point you read up to. To collect them, page until an event's id is at or below it. Only `id` and `encoded_event` are always present. Events are either end-to-end encrypted or unencrypted, such as messages sent before the conversation was encrypted. Encrypted events carry `conversation_key_version`, and usually `conversation_token` and `message_event_signature`; treat an encrypted event without `message_event_signature` as unverified. An event without `conversation_key_version` is unencrypted. Decode each `encoded_event` client-side, and decrypt it with the conversation key named by `conversation_key_version` when that is present. A page holds up to `max_results` events and can hold fewer while `has_more` is true. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_message_event.fields` | string (enum)[] |  | A comma separated list of ChatMessageEvent fields to display. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  | The maximum number of events to return. _(default=10, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | The next_token from a previous response, to fetch the next page. |

## get_chat_conversations

Retrieves a list of Chat conversations for the authenticated user's inbox, newest first: the most recently active conversation comes first. To find the chat with a particular person, start with participant_query set to their @username or name; with expansions=participant_ids, user.fields=receives_your_chat says how you can message each match. The unread, last_read_event_id and newest_event_id fields give your read state, computed from your latest read receipt and each conversation's latest notifying message. Request them with chat_conversation.fields=unread,last_read_event_id,newest_event_id. The filters unread_only, type, is_archived, is_muted, participant_ids, participant_query, start_time and end_time are optional, and all filters must match (AND). participant_query keeps conversations where another participant's username, or a word of their display name, starts with the query, ignoring case and accents; with a leading @ it matches usernames only. It considers the 100 people who best match the query, uses only public profile information, and never matches group names, nicknames or messages. start_time and end_time apply to the time of each conversation's latest message. Each page covers max_results conversations and returns those that match, so a page can hold fewer than max_results, or none, while meta.next_token is set and has_more is true: keep paging, passing meta.next_token as pagination_token. Once a page reaches a conversation whose latest message is older than start_time, has_more is false. A pagination_token only works with the same filters as the request that returned it; with other filters, the request fails with a 400. When both are provided, `start_time` must be earlier than `end_time`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_conversation.fields` | string (enum)[] |  | A comma separated list of ChatConversation fields to display. _(minItems=1)_ |
| `end_time` | string |  | ISO 8601, e.g. 2026-10-17T00:00:00Z. Chats whose latest message is before this time. |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `is_archived` | boolean |  | true: only archived; false: only not archived. Omit for both. |
| `is_muted` | boolean |  | true: only muted; false: only not muted. Omit for both. |
| `max_results` | integer |  | Conversations covered per page (1-1000, default 200). Filtered pages can return fewer. _(default=200, minimum=1, maximum=1000)_ |
| `pagination_token` | string |  | meta.next_token from the previous page. Send the same filters with it, or the request fails. |
| `participant_ids` | string[] |  | Comma-separated numeric user IDs (1-10), all in the chat. Names or @handles: use participant_query. _(minItems=1, maxItems=10)_ |
| `participant_query` | string |  | Start here to find someone's chat: their @username or a word of their name (1-50 chars). |
| `start_time` | string |  | ISO 8601, e.g. 2026-10-16T00:00:00Z. Chats whose latest message is at or after this time. |
| `type` | string (enum) |  | Only direct (1:1) or only group conversations. Omit for both. Values: `direct`, `group`. |
| `unread_only` | boolean |  | Return only unread conversations. A page can be short; keep paging while has_more. _(default=False)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_chat_message_request

Retrieves the message request state of a 1:1 Chat conversation and its newest message events. Like opening the request in an X app, reading it marks the returned messages as delivered and updates the unread badge.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_message_request_detail.fields` | string (enum)[] |  | A comma separated list of ChatMessageRequestDetail fields to display. _(minItems=1)_ |
| `id` | string | ✅ | The other user's ID, or both user IDs joined by a hyphen. |

## get_chat_message_requests

Retrieves the authenticated user's pending Chat message requests from one inbox. Message contents are end-to-end encrypted unless the conversation is unencrypted. Accepting or deleting requests between pages can skip or repeat requests, and a page can be empty while `next_token` is set.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_message_request.fields` | string (enum)[] |  | A comma separated list of ChatMessageRequest fields to display. _(minItems=1)_ |
| `inbox_type` | string (enum) |  | Which message request inbox to list: `you_may_know` (the apps' Priority tab) or `low_quality` (th... Values: `you_may_know`, `low_quality`. _(default=you_may_know)_ |
| `max_results` | integer |  | The maximum number of message requests to return. _(default=10, minimum=1, maximum=50)_ |
| `pagination_token` | string |  | The next_token from a previous response, to fetch the next page. |

## get_chat_moderators

Returns the authenticated broadcaster's persistent moderators as User resources. The list applies to all of their current and future broadcast chats.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_communities_by_id

Retrieves details of a specific Community by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `community.fields` | string (enum)[] |  | A comma separated list of Community fields to display. _(minItems=1)_ |
| `id` | string | ✅ |  |

## get_lists_by_id

Retrieves details of a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `list.fields` | string (enum)[] |  | A comma separated list of List fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_lists_followers

Retrieves a list of Users who follow a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A 64-bit signed integer. |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_lists_members

Retrieves a list of Users who are members of a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A 64-bit signed integer. |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_lists_posts

Retrieves a list of Posts associated with a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_news

Retrieves news story by its ID. Each returned story includes a `url` deeplinking to its x.com page.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `news.fields` | string (enum)[] |  | A comma separated list of News fields to display. _(minItems=1)_ |

## get_posts_liking_users

Retrieves a list of Users who liked a specific Post by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_scheduled_broadcast

Returns a single scheduled broadcast by its alphanumeric broadcast id.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |

## get_scheduled_call

Returns a scheduled call the authenticated user organizes or is invited to, at its occurrence running now or its next one within a year: its time, call, recurrence and who is invited and how they answered. Changes can take a few seconds to show here. Use scheduled_call.fields to select which fields are returned.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `call.fields` | string (enum)[] |  | A comma separated list of Call fields to display. _(minItems=1)_ |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `scheduled_call.fields` | string (enum)[] |  | A comma separated list of ScheduledCall fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_source

Returns one of the authenticated user's stream sources. Poll it after starting an encoder and wait for `is_stream_active` before going live. The stream key is not included; read it with GET /2/sources/:id/stream_key.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Source id (19 digits), from GET /2/sources. |

## get_spaces_by_creator_ids

Retrieves details of Spaces created by specified User IDs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `space.fields` | string (enum)[] |  | A comma separated list of Space fields to display. _(minItems=1)_ |
| `topic.fields` | string (enum)[] |  | A comma separated list of Topic fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |
| `user_ids` | string[] | ✅ |  _(minItems=1, maxItems=100)_ |

## get_spaces_by_id

Retrieves details of a specific Space by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `space.fields` | string (enum)[] |  | A comma separated list of Space fields to display. _(minItems=1)_ |
| `topic.fields` | string (enum)[] |  | A comma separated list of Topic fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_spaces_by_ids

Retrieves details of multiple Spaces by their IDs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `ids` | string[] | ✅ |  _(minItems=1, maxItems=100)_ |
| `space.fields` | string (enum)[] |  | A comma separated list of Space fields to display. _(minItems=1)_ |
| `topic.fields` | string (enum)[] |  | A comma separated list of Topic fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_spaces_posts

Retrieves a list of Posts shared in a specific Space by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_usage_credits

Returns the payer's developer-platform credit balance in USD. total_balance is max(0, prepaid_balance + free_balance); prepaid_balance may be negative.

_No arguments._

## get_users_blocking

Returns the Users that the given User is blocking.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(minimum=1, maximum=1000)_ |
| `pagination_token` | string |  |  |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_bookmark_folders

Retrieves a list of Bookmark folders created by the authenticated user. To get the next page, send `meta.next_token` as `pagination_token`; the last page has no `next_token`. A page currently holds at most 20 folders, even when `max_results` is higher.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `max_results` | integer |  | The most results to return in a page. A page currently holds at most 20. _(minimum=1, maximum=100)_ |
| `pagination_token` | string |  | `meta.next_token` from the previous page. A 64-bit signed integer. |

## get_users_bookmarks

Retrieves a list of Posts bookmarked by the authenticated user. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `max_results` | integer |  |  _(minimum=1, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_bookmarks_by_folder_id

Retrieves Posts in a specific Bookmark folder by its ID for the authenticated user. To get the next page, send `meta.next_token` as `pagination_token`, and keep paging until a response has no `next_token`; that last response can be empty. A page currently holds at most 20 Posts, even when `max_results` is higher. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `folder_id` | string | ✅ |  |
| `id` | string | ✅ | The authenticated user's numeric ID, not `me`: the `id` from Get My User (`GET /2/users/me`). |
| `max_results` | integer |  | The most results to return in a page. A page currently holds at most 20. _(minimum=1, maximum=100)_ |
| `pagination_token` | string |  | `meta.next_token` from the previous page. A 64-bit signed integer. |

## get_users_followed_lists

Retrieves a list of Lists followed by a specific User by their ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `list.fields` | string (enum)[] |  | A comma separated list of List fields to display. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A 64-bit signed integer. |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_liked_posts

Retrieves a list of Posts liked by a specific User by their ID. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(minimum=5, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_list_memberships

Retrieves a list of Lists that a specific User is a member of by their ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `list.fields` | string (enum)[] |  | A comma separated list of List fields to display. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_me

Retrieves details of the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_me_followers

Returns the Users who follow the authenticated user. Same results as `GET /2/users/{id}/followers` with your own user ID, without looking it up.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  | The maximum number of users to return. _(minimum=1, maximum=1000)_ |
| `pagination_token` | string |  | The next_token or previous_token from a previous response, to fetch that page. A base32hex-encode... |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_me_following

Returns the Users the authenticated user follows. Same results as `GET /2/users/{id}/following` with your own user ID, without looking it up.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  | The maximum number of users to return. _(minimum=1, maximum=1000)_ |
| `pagination_token` | string |  | The next_token or previous_token from a previous response, to fetch that page. A base32hex-encode... |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_owned_lists

Retrieves a list of Lists owned by a specific User by their ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `list.fields` | string (enum)[] |  | A comma separated list of List fields to display. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A 64-bit signed integer. |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_pinned_lists

Retrieves a list of Lists pinned by the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `list.fields` | string (enum)[] |  | A comma separated list of List fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_public_key

Returns a user's registered public keys for X Chat encryption. Every key field is returned by default, so public_key.fields can be left out. It takes public_key, signing_public_key, identity_public_key_signature, public_key_version, juicebox_config, connected_apps, connected_apps_version and connected_apps_binding_signature.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Numeric user ID, not `me`. For your own keys, use the `id` from Get My User (`GET /2/users/me`). |
| `public_key.fields` | string (enum)[] |  | A comma separated list of PublicKey fields to display. _(minItems=1)_ |

## get_users_public_keys

Returns the public keys that up to 100 users registered for X Chat encryption, looked up by numeric user ID. Each key carries the user_id of the user it belongs to. Every key field is returned by default, so public_key.fields can be left out. It takes public_key, signing_public_key, identity_public_key_signature, public_key_version, juicebox_config, connected_apps, connected_apps_version, connected_apps_binding_signature and user_id.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `ids` | string[] | ✅ | Comma-separated numeric user IDs (1-100), not @usernames. _(minItems=1, maxItems=100)_ |
| `public_key.fields` | string (enum)[] |  | A comma separated list of PublicKey fields to display. _(minItems=1)_ |

## get_users_timeline

Retrieves a reverse chronological list of Posts in the authenticated user's Timeline. When both are provided, `start_time` must be earlier than `end_time`. When both are provided, `since_id` must be less than `until_id`. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `end_time` | string |  | Must be on or after 2010-11-06. |
| `exclude` | string (enum)[] |  |  |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(minimum=1, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `since_id` | string |  |  |
| `start_time` | string |  | Must be on or after 2010-11-06. |
| `until_id` | string |  |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## go_live_scheduled_broadcast

Publishes a schedule that was created or updated with `manual_publish: true`. Without that flag the coordinator auto-publishes at start and this call is rejected.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |

## list_broadcasts

Returns the authenticated user's live-video broadcasts, or selected owned broadcasts when ids are provided. At most one of `ids`, `max_results` may be provided. At most one of `ids`, `pagination_token` may be provided.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `broadcast.fields` | string (enum)[] |  | A comma separated list of Broadcast fields to display. _(minItems=1)_ |
| `ids` | string[] |  | Comma-separated broadcast IDs to retrieve instead of listing broadcasts. _(minItems=1, maxItems=100)_ |
| `max_results` | integer |  |  _(minimum=1, maximum=100)_ |
| `pagination_token` | string |  |  |

## list_live_categories

Returns the live categories a host can pick when going live, in display order. Pass a category's `id` as `live_category_id` on POST /2/broadcasts. Ids are permanent; names can change, so store the id and show the current name. The whole list is returned in one response, without paging.

_No arguments._

## list_scheduled_broadcasts

Returns scheduled broadcasts owned by the authenticated user.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `max_results` | integer |  |  _(minimum=1, maximum=100)_ |
| `newest_start_time` | string |  |  |
| `oldest_start_time` | string |  |  |
| `pagination_token` | string |  |  |

## list_scheduled_calls

Returns the X calls on the authenticated user's calendar, earliest first: events on their X Calls calendar, and events on the Microsoft Outlook calendars they linked to X whose conference is an X call. Calls still running at start_time are included. The window defaults to the next 24 hours and may span at most 7 days. Use scheduled_call.fields to select which fields are returned. When both are provided, `start_time` must be earlier than `end_time`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `call.fields` | string (enum)[] |  | A comma separated list of Call fields to display. _(minItems=1)_ |
| `end_time` | string |  | Calls starting before this time (RFC 3339). Defaults to 24 hours after start_time. |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  | The most calls to return. Defaults to 20. _(minimum=1, maximum=100)_ |
| `scheduled_call.fields` | string (enum)[] |  | A comma separated list of ScheduledCall fields to display. _(minItems=1)_ |
| `start_time` | string |  | Calls still running at this time or starting after it (RFC 3339). Defaults to now. |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## list_sources

Returns the authenticated user's RTMP/RTMPS stream sources. A source's `id` is the `source_id` that POST /2/broadcasts and scheduled broadcasts take. Stream keys are not included; read one with GET /2/sources/:id/stream_key.

_No arguments._

## mark_chat_conversation_read

Marks a specific Chat conversation as read on behalf of the authenticated user. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient. Without action_signatures the conversation is marked read up to its newest event and the read receipt is unsigned. With one action signature over a MarkConversationReadEvent, the server sends that signed read receipt, marking the conversation read up to the event it names. For 1:1 non-self conversations, a connected app signing on behalf of the user supplies message_event_signature.third_party_app_signature with all top-level signature fields omitted.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action_signatures` | object[] |  | Signature over the read receipt (a MarkConversationReadEvent). Omit to send it unsigned. |
| `action_signatures[].encoded_message_event_detail` | string | ✅ | Base64-encoded Thrift MessageEventDetail for the signed action. |
| `action_signatures[].message_event_signature` | object | ✅ | Message event signature supplied with an action signature. Provide either the top-level signature... |
| `action_signatures[].message_event_signature.message_signing_key_info_list` | object[] |  | List of signing key information for message verification. |
| `action_signatures[].message_event_signature.public_key_version` | string |  | The version of the public key used for signing. |
| `action_signatures[].message_event_signature.signature` | string |  | The signature of the message event. |
| `action_signatures[].message_event_signature.signature_version` | string |  | The version of the signature algorithm. |
| `action_signatures[].message_event_signature.signing_public_key` | string |  | The public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature` | object |  | Signature produced by a connected app signing on behalf of the user. When present, all top-level ... |
| `action_signatures[].message_event_signature.third_party_app_signature.client_application_id` | string |  | Optional client application ID of the connected app; when provided, it must match the calling app. |
| `action_signatures[].message_event_signature.third_party_app_signature.owner_user_id` | string |  | Optional user ID of the account that owns the connected app; when provided, it must match the app... |
| `action_signatures[].message_event_signature.third_party_app_signature.public_key_version` | string | ✅ | The version of the connected app's public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature` | string | ✅ | Base64-encoded signature produced by the connected app. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature_version` | string | ✅ | The version of the signature algorithm. |
| `action_signatures[].message_id` | string | ✅ | Client-generated ID of the message being signed. |
| `action_signatures[].signature_payload` | string |  | Payload string the client signed; used only in server-side failure logs. |
| `id` | string | ✅ |  |

## mark_chat_conversation_unread

Marks a specific Chat conversation as unread on behalf of the authenticated user. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |

## media_upload

Uploads a media file in one request and returns its id. Send the file base64-encoded in media (raw bytes in multipart bodies). For a Post, set media_category to tweet_image (JPG, PNG, GIF or WEBP, up to 5 MB) or tweet_gif, then pass the returned id in media.media_ids on Create or Edit Post. DM media uses dm_image or dm_gif. For video, use Initialize Media Upload. Needs the OAuth2 scope `media`.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `additional_owners` | string |  | Comma-separated list of user IDs who can use this media. |
| `media` | string | ✅ | The media file to upload: base64-encoded in JSON bodies, raw bytes in multipart bodies. |
| `media_category` | string (enum) | ✅ | The category of the media being uploaded. Values: `tweet_image`, `tweet_video`, `tweet_gif`, `dm_image`, `dm_video`, `dm_gif`, `subtitles`. |

## mute_chat_user

Prevents a user from posting messages in all of a broadcaster's chats. Without `broadcast_id` or `host_id`, the user is muted in the authenticated user's own chats. Moderators pass `host_id`, or the `broadcast_id` of a live broadcast, to mute the user in that host's chats. When `end_at_ms` is provided, the mute expires at that time.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `broadcast_id` | string |  | A live broadcast whose host's chats the user is muted in. Required with `message_id`. Cannot be c... |
| `end_at_ms` | string |  | The Unix timestamp in milliseconds when the mute expires. Omit this field to mute indefinitely. |
| `host_id` | string |  | The host whose chats the user is muted in. The authenticated user must be that host or one of the... |
| `message_id` | string |  | A chat message in `broadcast_id` to remove while muting the user. |
| `user_id` | string | ✅ | The user to mute. |

## pin_list

Causes the authenticated user to pin a specific List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `list_id` | string | ✅ |  |

## remove_chat_moderator

Removes a moderator from the authenticated broadcaster's persistent list and returns the updated moderator user IDs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `user_id` | string | ✅ | A 64-bit signed integer. |

## remove_lists_member_by_user_id

Removes a User from a List by their ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `user_id` | string | ✅ |  |

## respond_to_scheduled_call

Accepts, declines or tentatively accepts an invitation to a scheduled call for the authenticated user. For a recurring call, scope and occurrence_start_time pick the occurrences the answer is for: all of them (the default), one, or one and every one after it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `occurrence_start_time` | string |  | Start of the occurrence that scope this or this_and_following refers to (RFC 3339). |
| `response` | string (enum) | ✅ | The answer to the invitation. Values: `accepted`, `declined`, `tentative`. |
| `scope` | string (enum) |  | Which occurrences of a recurring call: all (the default without occurrence_start_time), this (the... Values: `all`, `this`, `this_and_following`. |

## schedule_call

Puts an X call on the authenticated user's X Calls calendar, with them as its organizer, and invites people to it. The call exists right away: share its join_url, or put an agent in it at start time with POST /2/calls/:id/join. A recurrence (an RFC 5545 RRULE) repeats it. Invitees get an email unless notify_invitees is false.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string |  | What the call is about. |
| `duration_minutes` | integer |  | How long the call lasts, in minutes. Defaults to 30; at most 31 days. _(minimum=1, maximum=44640)_ |
| `invitee_ids` | string[] |  | X user ids of the people to invite. _(maxItems=25)_ |
| `notify_invitees` | boolean |  | Whether invitees get an email about the call. Defaults to true. |
| `recurrence` | string |  | RFC 5545 RRULE to repeat the call by, such as FREQ=WEEKLY;BYDAY=MO; the RRULE: prefix is optional. |
| `start_time` | string | ✅ | When the call starts (RFC 3339); not in the past. |
| `time_zone` | string |  | IANA time zone the recurrence follows, such as America/Los_Angeles. |
| `title` | string |  | Title invitees see. |

## search_communities

Retrieves a list of Communities matching the specified search query.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `community.fields` | string (enum)[] |  | A comma separated list of Community fields to display. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=10, minimum=10, maximum=100)_ |
| `next_token` | string |  |  |
| `pagination_token` | string |  |  |
| `query` | string | ✅ |  |

## search_spaces

Retrieves a list of Spaces matching the specified search query.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `query` | string | ✅ |  |
| `space.fields` | string (enum)[] |  | A comma separated list of Space fields to display. _(minItems=1)_ |
| `state` | string (enum) |  |  Values: `live`, `scheduled`, `all`. _(default=all)_ |
| `topic.fields` | string (enum)[] |  | A comma separated list of Topic fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## search_users

Retrieves a list of Users matching a search query.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=1000)_ |
| `next_token` | string |  |  |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `query` | string | ✅ | A name or @username (1-50 chars): letters and digits in any language, spaces, and _ ' . - @ & " |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## send_chat_message

Sends a message or reaction to a Chat conversation, which you can find with `participant_query` on Get Chat Conversations. Send it end-to-end encrypted by default: `encoded_message_create_event`, built with the Chat XDK. Plaintext `content` is only a fallback for a 1:1 chat that X Chat can't encrypt: use it only when the recipient's `receives_your_chat` user field (`user.fields=receives_your_chat`) is `unencrypted`. Enterprise apps can use `content.message` to send a message request to a user who doesn't follow or trust them yet when the recipient's inbox is open; the response sets `is_message_request` to `true` when delivered as a message request. When `content` is refused, nothing is sent and the problem's `detail` says why; HTTP 400 https://api.x.com/2/problems/encryption-required means the chat can be encrypted or is a group, so send it encrypted instead. A recipient you can't message (closed inbox, system account, or a block) returns HTTP 403 https://api.x.com/2/problems/recipient-not-messageable. On an encrypted send, HTTP 400 https://api.x.com/2/problems/conversation-key-out-of-date means the conversation key was rotated (re-fetch via Get Chat Conversation Keys and re-encrypt) and HTTP 400 https://api.x.com/2/problems/recipient-key-changed means a participant registered a newer public key (re-fetch public keys and re-initialize or rotate conversation keys).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | object |  | Unencrypted fallback: use only when the recipient's `receives_your_chat` is `unencrypted`. |
| `content.message` | object |  | A text message. |
| `content.message.text` | string | ✅ | Text of the message. |
| `content.reaction_add` | object |  | Adds a reaction to a message. |
| `content.reaction_add.emoji` | string | ✅ | Emoji of the reaction. |
| `content.reaction_add.event_id` | string | ✅ | ID of the message event the reaction is on. |
| `content.reaction_remove` | object |  | Removes a reaction from a message. |
| `content.reaction_remove.emoji` | string | ✅ | Emoji of the reaction. |
| `content.reaction_remove.event_id` | string | ✅ | ID of the message event the reaction is on. |
| `conversation_token` | string |  | Optional conversation token. |
| `encoded_message_create_event` | string |  | Default. The end-to-end encrypted message: a base64 Thrift MessageCreateEvent from the Chat XDK. |
| `encoded_message_event_signature` | string |  | Base64-encoded Thrift MessageEventSignature for message verification. |
| `id` | string | ✅ | A conversation's id from Get Chat Conversations, or the recipient's user ID for a 1:1 chat. |
| `message_id` | string | ✅ | Unique identifier for this message. |
| `xdk_version` | string |  | Version of the Chat XDK that produced the payload. |

## send_chat_typing_indicator

Sends a typing indicator to a specific Chat conversation on behalf of the authenticated user. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |

## unarchive_chat_conversation

Unarchives a Chat conversation for the authenticated user only. Unarchiving a conversation that is not archived changes nothing. Works for group and 1:1 conversations. For 1:1 conversations, provide the recipient's user ID; the server constructs the canonical conversation ID from the authenticated user and recipient. For 1:1 non-self conversations, a connected app signing on behalf of the user supplies action_signatures[].message_event_signature.third_party_app_signature with all top-level signature fields omitted.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action_signatures` | object[] |  | Signatures for this action, forwarded in the order they are sent. |
| `action_signatures[].encoded_message_event_detail` | string | ✅ | Base64-encoded Thrift MessageEventDetail for the signed action. |
| `action_signatures[].message_event_signature` | object | ✅ | Message event signature supplied with an action signature. Provide either the top-level signature... |
| `action_signatures[].message_event_signature.message_signing_key_info_list` | object[] |  | List of signing key information for message verification. |
| `action_signatures[].message_event_signature.public_key_version` | string |  | The version of the public key used for signing. |
| `action_signatures[].message_event_signature.signature` | string |  | The signature of the message event. |
| `action_signatures[].message_event_signature.signature_version` | string |  | The version of the signature algorithm. |
| `action_signatures[].message_event_signature.signing_public_key` | string |  | The public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature` | object |  | Signature produced by a connected app signing on behalf of the user. When present, all top-level ... |
| `action_signatures[].message_event_signature.third_party_app_signature.client_application_id` | string |  | Optional client application ID of the connected app; when provided, it must match the calling app. |
| `action_signatures[].message_event_signature.third_party_app_signature.owner_user_id` | string |  | Optional user ID of the account that owns the connected app; when provided, it must match the app... |
| `action_signatures[].message_event_signature.third_party_app_signature.public_key_version` | string | ✅ | The version of the connected app's public key used for signing. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature` | string | ✅ | Base64-encoded signature produced by the connected app. |
| `action_signatures[].message_event_signature.third_party_app_signature.signature_version` | string | ✅ | The version of the signature algorithm. |
| `action_signatures[].message_id` | string | ✅ | Client-generated ID of the message being signed. |
| `action_signatures[].signature_payload` | string |  | Payload string the client signed; used only in server-side failure logs. |
| `id` | string | ✅ | The ID of the conversation: a group ID starting with `g`, the other user's ID for a 1:1 conversat... |

## unfollow_list

Causes the authenticated user to unfollow a List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `list_id` | string | ✅ |  |

## unmute_chat_user

Allows a muted user to post messages in a broadcaster's chats again. Without `broadcast_id` or `host_id`, the user is unmuted in the authenticated user's own chats. Moderators pass `host_id`, or the `broadcast_id` of a live broadcast, to unmute the user in that host's chats.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `broadcast_id` | string |  | A live broadcast whose host's chats the user is unmuted in. Cannot be combined with `host_id`. |
| `host_id` | string |  | The host whose chats the user is unmuted in. The authenticated user must be that host or one of t... |
| `user_id` | string | ✅ | A 64-bit signed integer. |

## unpin_list

Causes the authenticated user to unpin a List by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `list_id` | string | ✅ |  |

## update_broadcast

Changes the title, chat option or live category of one of the authenticated user's broadcasts and returns the broadcast. Send at least one of `title`, `chat_option` and `live_category_id`; fields left out keep their values. A broadcast can be updated before it starts, while it is live and after it has ended. A 409 `conflict` means the broadcast can't be edited, for example because it was deleted or moderated.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `chat_option` | integer |  | Who can chat: 0 default, 1 chat off, 2 everyone, 3 verified accounts, 4 accounts the host follows... _(minimum=0, maximum=6)_ |
| `id` | string | ✅ |  |
| `live_category_id` | string |  | New live category, e.g. `gaming`. Ids come from GET /2/broadcasts/categories; an unknown id is a ... |
| `title` | string |  | New broadcast title. |

## update_lists

Updates the details of a specific List owned by the authenticated user by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string |  | New description for the List (up to 100 characters). |
| `id` | string | ✅ |  |
| `name` | string |  | New name for the List (1-25 characters). |
| `private` | boolean |  | Whether the List is private. |

## update_scheduled_broadcast

Updates a scheduled broadcast before it starts. Path `:id` is the broadcast id; the body must include `scheduled_broadcast_id`, `scheduled_start_ms` and `scheduled_end_ms`. Other fields left out keep their values. Passing a stream key as `source_id` is deprecated and stops working when the /2/users/:id/sources and /2/users/:id/broadcasts routes reach end of life on January 1, 2027; pass the source's `id` from GET /2/sources instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `available_for_replay` | boolean |  | Enable replay. |
| `chat_option` | string |  | Who can chat (numeric string): `0` default, `1` chat off, `2` everyone, `3` verified accounts, `4... |
| `description` | string |  | Description. |
| `id` | string | ✅ |  |
| `is_locked` | boolean |  | Lock the broadcast. |
| `live_category_id` | string |  | New live category, e.g. `gaming`. Ids come from GET /2/broadcasts/categories; an unknown id is a ... |
| `locale` | string |  | Locale. |
| `manual_publish` | boolean |  | If true, do not auto-publish at start; call POST .../live when ready. |
| `roll_forward` | boolean |  | Deprecated: recurring schedules are being retired and `true` will be rejected. |
| `scheduled_broadcast_id` | string | ✅ | Numeric scheduler id from create/list/get. |
| `scheduled_end_ms` | string | ✅ | End time, ms since Unix epoch (decimal string). |
| `scheduled_start_ms` | string | ✅ | Start time, ms since Unix epoch (decimal string). |
| `source_id` | string |  | Source to bind: a source's `id` from GET /2/sources. A stream key is also accepted but deprecated... |
| `thumbnail_media_id` | string |  | Pre-live slate media id (numeric string). |
| `title` | string |  | Title / status text. |

## update_scheduled_call

Moves, renames or re-invites a scheduled call the authenticated user organizes. Only the fields sent change. For a recurring call, scope and occurrence_start_time pick the occurrences: all of them (the default), one, or one and every one after it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string |  | What the call is about. |
| `duration_minutes` | integer |  | How long the call lasts, in minutes. _(minimum=1, maximum=44640)_ |
| `id` | string | ✅ |  |
| `invitee_ids` | string[] |  | Everyone to invite: replaces the invite list. At most 25 of them may be people not invited yet. _(minItems=1, maxItems=100)_ |
| `notify_invitees` | boolean |  | Whether invitees get an email about the change. Defaults to true. |
| `occurrence_start_time` | string |  | Start of the occurrence that scope this or this_and_following refers to (RFC 3339). |
| `recurrence` | string |  | RFC 5545 RRULE to repeat the call by, such as FREQ=WEEKLY;BYDAY=MO. |
| `scope` | string (enum) |  | Which occurrences of a recurring call: all (the default without occurrence_start_time), this (the... Values: `all`, `this`, `this_and_following`. |
| `start_time` | string |  | When the call (or the chosen occurrence) starts now (RFC 3339). |
| `time_zone` | string |  | IANA time zone the recurrence follows. |
| `title` | string |  | Title invitees see. |

## update_source

Renames one of the authenticated user's stream sources.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Source id (19 digits), from GET /2/sources. |
| `name` | string | ✅ | New label for the source. |

## users_id_block

Causes the source User to block the target User. A block also removes any follow between the two Users, in both directions, and unblocking does not restore it. Each call blocks one account: block only accounts the authenticated User named or approved, because finding or reviewing accounts is not approval to block them.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ |  |
| `target_user_id` | string | ✅ |  |

## users_id_unblock

Causes the source User to unblock the target User. Unblocking does not restore any follow the block removed, so blocking and then unblocking a follower removes them as a follower: do that only for followers the authenticated User approved removing.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `source_user_id` | string | ✅ |  |
| `target_user_id` | string | ✅ |  |
