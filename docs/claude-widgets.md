# `widgets` (claude)

Native cards the app draws.

**15 tools**

| Tool | Summary |
|---|---|
| [`chart_display_v0`](#chart_display_v0) | Line, bar or scatter chart. |
| [`comparison_card_display_v0`](#comparison_card_display_v0) | Compare 2-3 products side by side. |
| [`featured_card_display_v0`](#featured_card_display_v0) | One product pick. |
| [`product_carousel_display_v0`](#product_carousel_display_v0) | Browse up to 6 products. |
| [`fetch_sports_data`](#fetch_sports_data) | Scores, standings and game stats. |
| [`itinerary_display_v0`](#itinerary_display_v0) | Day-by-day travel timeline. |
| [`link_preview_display_v0`](#link_preview_display_v0) | Preview cards for 1-6 links. |
| [`message_compose_v1`](#message_compose_v1) | Draft an email, text or other message. |
| [`places_list_display_v0`](#places_list_display_v0) | Photo list of places not sourced from Google. |
| [`places_map_display_v0`](#places_map_display_v0) | Map with markers or an itinerary. |
| [`places_search`](#places_search) | Search Google Places. |
| [`quiz_display_v0`](#quiz_display_v0) | Quiz or flashcards. |
| [`recipe_display_v0`](#recipe_display_v0) | Recipe with adjustable servings. |
| [`translation_display_v0`](#translation_display_v0) | Translation card. |
| [`weather_fetch`](#weather_fetch) | Current weather and forecast. |

## chart_display_v0

Line, bar or scatter chart.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `style` | string (enum) | ✅ |  Values: `line`, `bar`, `scatter`. |
| `series` | object[] | ✅ |  |
| `series[].name` | string |  |  |
| `series[].values` | number[] |  |  |
| `series[].points` | object[] |  |  |
| `title` | string |  |  |
| `x_axis` | object |  | data, min, max, scale, title |
| `y_axis` | object |  | data, min, max, scale, title |

## comparison_card_display_v0

Compare 2-3 products side by side.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  |
| `products[].name` | string | ✅ |  |
| `products[].attributes` | object[] | ✅ |  |
| `products[].price` | string |  |  |
| `products[].url` | string |  |  |
| `summary` | string | ✅ |  |

## featured_card_display_v0

One product pick.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  |
| `products[].name` | string | ✅ |  |
| `products[].blurb` | string |  |  |
| `products[].price` | string |  |  |
| `products[].url` | string |  |  |
| `summary` | string | ✅ |  |

## product_carousel_display_v0

Browse up to 6 products.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  |
| `products[].name` | string | ✅ |  |
| `products[].blurb` | string |  |  |
| `products[].price` | string |  |  |
| `products[].url` | string |  |  |
| `summary` | string | ✅ |  |

## fetch_sports_data

Scores, standings and game stats.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `data_type` | string (enum) | ✅ |  Values: `scores`, `standings`, `game_stats`. |
| `league` | string (enum) | ✅ |  Values: `nfl`, `nba`, `nhl`, `mlb`, `wnba`, `ncaafb`, `ncaamb`, `ncaawb`, `epl`, `la_liga`, `serie_a`, `bundesliga`, `ligue_1`, `mls`, `champions_league`, `world_cup`, `tennis`, `golf`, `nascar`, `cricket`, `mma`. |
| `game_id` | string |  |  |
| `team` | string |  |  |

## itinerary_display_v0

Day-by-day travel timeline.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `days` | object[] | ✅ |  |
| `days[].day_label` | string | ✅ |  |
| `days[].stops` | object[] | ✅ |  |
| `title` | string |  |  |
| `summary` | string | ✅ |  |

## link_preview_display_v0

Preview cards for 1-6 links.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `links` | object[] | ✅ |  |
| `links[].url` | string | ✅ |  |
| `links[].title` | string | ✅ |  |
| `links[].domain` | string |  |  |
| `links[].snippet` | string |  |  |
| `summary` | string | ✅ |  |

## message_compose_v1

Draft an email, text or other message.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `kind` | string (enum) | ✅ |  Values: `email`, `textMessage`, `other`. |
| `variants` | object[] | ✅ |  |
| `variants[].label` | string | ✅ |  |
| `variants[].body` | string | ✅ |  |
| `variants[].subject` | string |  |  |
| `summary_title` | string |  |  |

## places_list_display_v0

Photo list of places not sourced from Google.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `places` | object[] | ✅ |  |
| `places[].name` | string | ✅ |  |
| `places[].description` | string |  |  |
| `places[].tips` | string[] |  |  |
| `summary` | string | ✅ |  |

## places_map_display_v0

Map with markers or an itinerary.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `locations` | object[] |  |  |
| `days` | object[] |  |  |
| `mode` | string (enum) |  |  Values: `markers`, `itinerary`. |
| `show_route` | boolean |  |  |
| `travel_mode` | string (enum) |  |  Values: `driving`, `walking`, `transit`, `bicycling`. |
| `title` | string |  |  |
| `narrative` | string |  |  |

## places_search

Search Google Places.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `queries` | object[] | ✅ |  |
| `queries[].query` | string | ✅ |  |
| `queries[].max_results` | integer |  |  |
| `location_bias_lat` | number |  |  |
| `location_bias_lng` | number |  |  |
| `location_bias_radius` | number |  |  |

## quiz_display_v0

Quiz or flashcards.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `title` | string | ✅ |  |
| `questions` | object[] | ✅ |  |
| `questions[].id` | string | ✅ |  |
| `questions[].prompt` | string | ✅ |  |
| `questions[].question_type` | string (enum) | ✅ |  Values: `multiple_choice`. |
| `questions[].options` | object[] | ✅ |  |
| `questions[].correct_option_id` | string | ✅ |  |
| `questions[].explanation` | string | ✅ |  |
| `questions[].hint` | string |  |  |
| `questions[].correct_feedback` | string |  |  |
| `questions[].incorrect_feedback` | string |  |  |
| `initial_mode` | string (enum) |  |  Values: `quiz`, `flashcards`. |
| `description` | string |  |  |
| `summary` | string | ✅ |  |

## recipe_display_v0

Recipe with adjustable servings.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `title` | string | ✅ |  |
| `ingredients` | object[] | ✅ |  |
| `ingredients[].id` | string | ✅ |  |
| `ingredients[].name` | string | ✅ |  |
| `ingredients[].amount` | number | ✅ |  |
| `ingredients[].unit` | string (enum) |  |  Values: `g`, `kg`, `ml`, `l`, `tsp`, `tbsp`, `cup`, `fl_oz`, `oz`, `lb`, `pinch`. |
| `steps` | object[] | ✅ |  |
| `steps[].id` | string | ✅ |  |
| `steps[].title` | string | ✅ |  |
| `steps[].content` | string | ✅ |  |
| `steps[].timer_seconds` | integer |  |  |
| `base_servings` | integer |  |  |
| `description` | string |  |  |
| `notes` | string |  |  |

## translation_display_v0

Translation card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `source_text` | string | ✅ |  |
| `translation` | string | ✅ |  |
| `source_language` | string | ✅ |  |
| `target_language` | string | ✅ |  |
| `target_lang` | string | ✅ |  |
| `source_lang` | string |  |  |
| `pronunciation` | string |  |  |
| `summary` | string | ✅ |  |

## weather_fetch

Current weather and forecast.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `latitude` | number | ✅ |  |
| `longitude` | number | ✅ |  |
| `location_name` | string | ✅ |  |
