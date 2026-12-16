# `x` (mcp)

**13 tools**

| Tool | Summary |
|---|---|
| [`get_posts_by_id`](#get_posts_by_id) | Retrieves details of a specific Post by its ID. |
| [`get_posts_by_ids`](#get_posts_by_ids) | Retrieves details of multiple Posts by their IDs. |
| [`get_posts_counts_recent`](#get_posts_counts_recent) | Retrieves the count of Posts from the last 7 days matching a search query. |
| [`get_posts_quoted_posts`](#get_posts_quoted_posts) | Retrieves a list of Posts that quote a specific Post by its ID. |
| [`get_posts_reposted_by`](#get_posts_reposted_by) | Retrieves a list of Users who reposted a specific Post by its ID. |
| [`get_trends_by_woeid`](#get_trends_by_woeid) | Retrieves trending topics for a specific location identified by its WOEID. |
| [`get_users_by_id`](#get_users_by_id) | Retrieves details of a specific User by their ID. |
| [`get_users_by_username`](#get_users_by_username) | Retrieves details of a specific User by their username. |
| [`get_users_by_usernames`](#get_users_by_usernames) | Retrieves details of multiple Users by their usernames. |
| [`get_users_mentions`](#get_users_mentions) | Retrieves a list of Posts that mention a specific User by their ID. |
| [`get_users_posts`](#get_users_posts) | Retrieves a list of Posts authored by a specific User by their ID. |
| [`search_news`](#search_news) | Retrieves a list of News stories matching the specified search query. |
| [`search_posts_all`](#search_posts_all) | Retrieves Posts from the full archive matching a search query. |

## get_posts_by_id

Retrieves details of a specific Post by its ID. Each returned post includes a `url` deeplinking to it on x.com. Requires one post id in id. For several ids, use get_posts_by_ids.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_posts_by_ids

Retrieves details of multiple Posts by their IDs. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `ids` | string[] | ✅ |  _(minItems=1, maxItems=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_posts_counts_recent

Retrieves the count of Posts from the last 7 days matching a search query. At most one of `pagination_token`, `next_token` may be provided. The search string is query, not q. Date operators are since:YYYY-MM-DD or since:YYYY-MM-DD_HH:MM:SS_UTC (UTC only).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `end_time` | string |  |  |
| `granularity` | string (enum) |  |  Values: `minute`, `hour`, `day`. _(default=hour)_ |
| `next_token` | string |  | A base32hex-encoded pagination token. |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `query` | string | ✅ |  |
| `search_count.fields` | string |  |  |
| `since_id` | string |  |  |
| `start_time` | string |  | Must be within the last 7 days. |
| `until_id` | string |  |  |

## get_posts_quoted_posts

Retrieves a list of Posts that quote a specific Post by its ID. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `exclude` | string (enum)[] |  |  _(minItems=1)_ |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=10, minimum=10, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_posts_reposted_by

Retrieves a list of Users who reposted a specific Post by its ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(default=100, minimum=1, maximum=100)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_trends_by_woeid

Retrieves trending topics for a specific location identified by its WOEID. `meta.location` describes that location: its `woeid` and `name`, and when they are known its `country`, `country_code`, `place_type` (`town`, `country` or `supername`) and `parent_id`, the WOEID of the place that contains it. Each returned trend includes a `url` deeplinking to its x.com search.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `max_trends` | integer |  |  _(default=20, minimum=1, maximum=50)_ |
| `trend.fields` | string (enum)[] |  | A comma separated list of Trend fields to display. _(minItems=1)_ |
| `woeid` | integer | ✅ |  |

## get_users_by_id

Retrieves details of a specific User by their ID. Requires the numeric user id, not a username.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_by_username

Retrieves details of a specific User by their username. The handle is username (singular), 1 to 15 letters, digits or underscores.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |
| `username` | string | ✅ |  |

## get_users_by_usernames

Retrieves details of multiple Users by their usernames. usernames is a comma-separated string; each name is 1 to 15 letters, digits or underscores.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |
| `usernames` | string[] | ✅ |  _(minItems=1, maxItems=100)_ |

## get_users_mentions

Retrieves a list of Posts that mention a specific User by their ID. When both are provided, `start_time` must be earlier than `end_time`. When both are provided, `since_id` must be less than `until_id`. Each returned post includes a `url` deeplinking to it on x.com.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `end_time` | string |  | Must be on or after 2010-11-06. |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(minimum=5, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `since_id` | string |  |  |
| `start_time` | string |  | Must be on or after 2010-11-06. |
| `until_id` | string |  |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## get_users_posts

Retrieves a list of Posts authored by a specific User by their ID. When both are provided, `start_time` must be earlier than `end_time`. When both are provided, `since_id` must be less than `until_id`. Each returned post includes a `url` deeplinking to it on x.com. Requires the numeric user id, not a username. Resolve a handle with get_users_by_username first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `end_time` | string |  | Must be on or after 2010-11-06. |
| `exclude` | string (enum)[] |  |  _(minItems=1)_ |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `id` | string | ✅ |  |
| `max_results` | integer |  |  _(minimum=5, maximum=100)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `since_id` | string |  |  |
| `start_time` | string |  | Must be on or after 2010-11-06. |
| `until_id` | string |  |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |

## search_news

Retrieves a list of News stories matching the specified search query. Each returned story includes a `url` deeplinking to its x.com page. The search string is query, not q. max_age_hours is 1 to 720.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `max_age_hours` | integer |  |  _(default=168, minimum=1, maximum=720)_ |
| `max_results` | integer |  |  _(default=10, minimum=1, maximum=100)_ |
| `news.fields` | string (enum)[] |  | A comma separated list of News fields to display. _(minItems=1)_ |
| `query` | string | ✅ |  |

## search_posts_all

Retrieves Posts from the full archive matching a search query. At most one of `start_time`, `since_id` may be provided. At most one of `end_time`, `until_id` may be provided. At most one of `pagination_token`, `next_token` may be provided. Each returned post includes a `url` deeplinking to it on x.com. The search string is query, not q. Date operators are since:YYYY-MM-DD or since:YYYY-MM-DD_HH:MM:SS_UTC (UTC only).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `end_time` | string |  |  |
| `expansions` | string (enum)[] |  | A comma separated list of fields to expand. _(minItems=1)_ |
| `max_results` | integer |  |  _(default=10, minimum=10, maximum=500)_ |
| `media.fields` | string (enum)[] |  | A comma separated list of Media fields to display. _(minItems=1)_ |
| `next_token` | string |  | A base32hex-encoded pagination token. |
| `pagination_token` | string |  | A base32hex-encoded pagination token. |
| `place.fields` | string (enum)[] |  | A comma separated list of Place fields to display. _(minItems=1)_ |
| `poll.fields` | string (enum)[] |  | A comma separated list of Poll fields to display. _(minItems=1)_ |
| `post.fields` | string (enum)[] |  | A comma separated list of Post fields to display. _(minItems=1)_ |
| `query` | string | ✅ |  |
| `since_id` | string |  |  |
| `sort_order` | string (enum) |  |  Values: `recency`, `relevancy`. |
| `start_time` | string |  |  |
| `until_id` | string |  |  |
| `user.fields` | string (enum)[] |  | A comma separated list of User fields to display. _(minItems=1)_ |
