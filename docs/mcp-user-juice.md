# `user-juice` (mcp)

**13 tools**

| Tool | Summary |
|---|---|
| [`cancel_generation`](#cancel_generation) | Cancel a pending or processing generation. |
| [`create_generation`](#create_generation) | Start one or more Juice design generations from a brief. |
| [`delete_generation`](#delete_generation) | Permanently delete a generation’s stored HTML and hosted photographs (canceling it first if still running). |
| [`get_account`](#get_account) | Check the authenticated Juice account, active generation count, concurrency limits, and available credit balance. |
| [`get_generation`](#get_generation) | Inspect a generation’s current status, stage progress, token/image usage, share_url, and optionally its artifacts. |
| [`get_generation_download_url`](#get_generation_download_url) | Create a private, temporary download URL for a completed generation’s exact standalone HTML (html_url) and JSON bundle (json_url). |
| [`get_generation_html`](#get_generation_html) | Fetch the exact standalone HTML document produced by a completed generation inline as plain text. |
| [`get_generation_share`](#get_generation_share) | Read the active public share link for a generation if one exists. |
| [`list_generations`](#list_generations) | List generations in this Juice account, newest first, with optional status/source filtering and cursor pagination. |
| [`list_models`](#list_models) | List available Juice design models (such as juice-1 and alias juice-latest) and identify the default model. |
| [`share_generation`](#share_generation) | Create (or return the existing) public share URL for a completed generation so anyone with the link can view it. |
| [`unshare_generation`](#unshare_generation) | Revoke the public share link for a generation so the shared URL stops working immediately. |
| [`wait_for_generation`](#wait_for_generation) | Wait up to 55 seconds per call for one or more generations (gen_...) to finish generating the page and its photographs. |

## cancel_generation

Cancel a pending or processing generation. Steps already completed before cancellation are billed at usage; pending generations cost nothing. Terminal generations are returned unchanged.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## create_generation

Start one or more Juice design generations from a brief. Returns immediately by default (status "pending" or "processing"); follow with wait_for_generation and then get_generation_download_url (to download HTML directly to disk) or get_generation_html (for inline HTML).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `prompt` | string | ✅ | The brief, close to the user’s own words: what they asked for plus any real facts they gave (names, copy, prices, dates). Juice makes great pages from simple prompts; add detail only when the user asks for it. _(minLength=1, maxLength=32000)_ |
| `model` | string |  | Model ID (e.g. "juice-1" or "juice-latest"). Omit to use the default model. |
| `seed` | integer |  | Optional seed (0..2147483647) for reproducible sampling. _(minimum=0, maximum=2147483647)_ |
| `images` | string[] |  | Up to 4 input image URLs (https:// or data:image/...;base64,...) such as logos, product photos, or screenshots. _(minItems=1, maxItems=4)_ |
| `reference_ids` | string[] |  | Up to 5 completed generation IDs in this account whose visual system this new generation should build upon. _(minItems=1, maxItems=5)_ |
| `count` | integer |  | Number of distinct design directions to generate from this brief (1..4, default 1). _(minimum=1, maximum=4)_ |
| `external_reference` | string |  | Optional caller-defined correlation tag stored with the generation. _(maxLength=256)_ |
| `idempotency_key` | string |  | Optional idempotency key so retrying the same create call replays the existing generation(s) without charging twice. _(minLength=1, maxLength=255)_ |
| `client_request_id` | string |  | Optional caller request identifier (visible ASCII without spaces, echoed as client_request_id on the generation). _(minLength=1, maxLength=128)_ |
| `wait` | string (enum) |  | Whether to return immediately ("none", default) or hold up to wait_timeout_ms ("completed", max 55000ms per call). Values: `none`, `completed`. |
| `wait_timeout_ms` | integer |  | Max milliseconds to wait when wait="completed" (1000..55000, default 45000). _(minimum=1000, maximum=55000)_ |

## delete_generation

Permanently delete a generation’s stored HTML and hosted photographs (canceling it first if still running).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## get_account

Check the authenticated Juice account, active generation count, concurrency limits, and available credit balance.

_No arguments._

## get_generation

Inspect a generation’s current status, stage progress, token/image usage, share_url, and optionally its artifacts.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |
| `include_artifacts` | boolean |  | Include artifacts.html and artifacts.assets when true (default false). |

## get_generation_download_url

Create a private, temporary download URL for a completed generation’s exact standalone HTML (html_url) and JSON bundle (json_url). Any agent with shell or file access should prefer this over get_generation_html and download html_url directly to disk (e.g. curl -fsSL "<html_url>" -o juice.html) instead of rewriting the HTML byte-for-byte. If a sandboxed network blocks the download (e.g. HTTP 403), tell the user to add *.tryjuice.ai to their allowed domains (in Claude: Settings → Capabilities → Additional allowed domains), or fall back to get_generation_html if they prefer to continue anyway. The link is private (not publicly listed), needs no auth headers, and expires automatically.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Completed generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## get_generation_html

Fetch the exact standalone HTML document produced by a completed generation inline as plain text. If you have shell or file access, prefer get_generation_download_url and download html_url directly to disk instead of rewriting the HTML byte-for-byte. Build from this HTML 1:1 without restyling.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Completed generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## get_generation_share

Read the active public share link for a generation if one exists.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## list_generations

List generations in this Juice account, newest first, with optional status/source filtering and cursor pagination.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `limit` | integer |  | Page size (1..100, default 20). _(minimum=1, maximum=100)_ |
| `cursor` | string |  | Pagination cursor (next_cursor from a previous call). |
| `status` | string (enum) |  | Filter by job status. Values: `pending`, `processing`, `completed`, `failed`, `canceled`, `deleted`. |
| `source` | string (enum) |  | Filter by creation source. Values: `api`, `mcp`, `playground`. |

## list_models

List available Juice design models (such as juice-1 and alias juice-latest) and identify the default model.

_No arguments._

## share_generation

Create (or return the existing) public share URL for a completed generation so anyone with the link can view it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Completed generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## unshare_generation

Revoke the public share link for a generation so the shared URL stops working immediately.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string | ✅ | Generation ID (gen_...). _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |

## wait_for_generation

Wait up to 55 seconds per call for one or more generations (gen_...) to finish generating the page and its photographs. If timed_out is true, call wait_for_generation again until status is "completed".

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string |  | Single generation ID (gen_...) to wait for. _(pattern=^gen_[A-Za-z0-9_-]{24}$)_ |
| `ids` | string[] |  | Batch of up to 4 generation IDs to wait for together. _(minItems=1, maxItems=4)_ |
| `timeout_ms` | integer |  | Maximum milliseconds to wait in this call (1000..55000, default 45000). _(minimum=1000, maximum=55000)_ |
| `include_artifacts` | boolean |  | When true, include artifacts (html + hosted photo metadata) once completed. Prefer get_generation_download_url (to download directly) or get_generation_html for fetching HTML cleanly. |
