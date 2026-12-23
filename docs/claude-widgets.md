# `widgets` (claude)

Native cards the app draws.

**15 tools**

| Tool | Summary |
|---|---|
| [`chart_display_v0`](#chart_display_v0) | Display a simple chart (line, bar, or scatter) inline in the chat, rendered natively by the app. |
| [`comparison_card_display_v0`](#comparison_card_display_v0) | Show 2–3 products side-by-side in a comparison table with aligned attribute rows. |
| [`featured_card_display_v0`](#featured_card_display_v0) | Show your single best product pick as one rich card with a name, optional price, and a blurb on why it's the pick. |
| [`product_carousel_display_v0`](#product_carousel_display_v0) | Show a paged product carousel — one product per page, each with a 3-photo strip, name, price, and a short blurb. |
| [`fetch_sports_data`](#fetch_sports_data) | Use this tool whenever you need to fetch current, upcoming or recent sports data including scores, standings/rankings, and detailed game stats for the provided… |
| [`itinerary_display_v0`](#itinerary_display_v0) | Show a day-by-day travel timeline with tabbed days and a list of stops per day. |
| [`link_preview_display_v0`](#link_preview_display_v0) | Show 1–6 web links as preview cards with title, source, and an optional snippet. |
| [`message_compose_v1`](#message_compose_v1) | Draft a message (email, Slack, or text) with goal-oriented approaches based on what the user is trying to accomplish. |
| [`places_list_display_v0`](#places_list_display_v0) | Show a stacked list of places, each with up to 3 photos and a short description. |
| [`places_map_display_v0`](#places_map_display_v0) | Display locations on a map with your recommendations and insider tips. |
| [`places_search`](#places_search) | Search for places, businesses, restaurants, and attractions using Google Places. |
| [`quiz_display_v0`](#quiz_display_v0) | Generate an interactive multiple-choice quiz rendered as a card in the chat; the same questions can also be flipped through as flashcards (question on the fron… |
| [`recipe_display_v0`](#recipe_display_v0) | Display an interactive recipe with adjustable servings. |
| [`translation_display_v0`](#translation_display_v0) | Show a translation card when the user asks how to say, write or translate a specific short passage (a message, sentence, phrase or a few lines) into another la… |
| [`weather_fetch`](#weather_fetch) | Display weather information. |

## chart_display_v0

Display a simple chart (line, bar, or scatter) inline in the chat, rendered natively by the app. Use this for quick, standard charts of a small dataset that is already in the conversation or that you just computed or looked up: a trend over time, a comparison across a handful of categories, or the relationship between two numeric variables. Typical triggers: the user pastes or describes some numbers and asks to "plot", "chart" or "graph" them; a short table you produced would be clearer as a line or bar chart; the user asks how a quantity changed over a period and you have the values.

Prefer this tool over the Visualizer (the visualize server's show_widget tool) for these plain charts: it renders immediately, needs no code, and matches the app's design system. Use the Visualizer or an artifact instead when the request needs anything this tool cannot draw: pie, donut, stacked or area charts, annotations or callouts, multiple panels or dashboards, interactivity beyond basic tooltips, custom styling, maps or diagrams, very large datasets, or a visual the user wants to iterate on or download. Never draw the same chart with both tools.

Capabilities and limits: "style" is "line", "bar" or "scatter". Line and bar charts plot each series' "values" against categorical x positions, so put the x labels (dates, names, buckets) in "x_axis.data", one label per value, in order. Scatter charts use per-series "points" with numeric x and y. At most 12 series and 2,000 points per series are drawn; keep charts small and legible (ideally 6 series or fewer). "y_axis.scale": "log" is supported; axis "min"/"max" set explicit bounds for line and scatter charts (bar charts always start at zero). Give the chart a short descriptive "title", and set an axis "title" to the units when that helps interpretation. Name each series when there is more than one so a legend is drawn.

Do not use this tool when a sentence or a small table answers the question, for a single number, or when you would have to invent or estimate the data. After the chart renders, state the key takeaway in one or two sentences instead of restating every data point.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `series` | object[] | ✅ | Required. The data of one or more data series the chart is to display. This is an array so that you can provide multiple series at once (for a multi-line chart for example). |
| `series[].name` | string |  | Optional. The name of this data series. If a value is provided for this, it means the chart will be rendered with a Legend, and this name will be used in the legend. |
| `series[].points` | object[] |  | The actual data of a 2d series. This is required for a scatter chart and should be a list of points. In a bar or line chart, this should be omitted and you should use 'values' instead. |
| `series[].points[].x` | number | ✅ | The x value of the point |
| `series[].points[].y` | number | ✅ | The y value of the point |
| `series[].values` | number[] |  | The actual data of a 1d series. This is required for a bar or line chart and should be a list of numbers. In a scatter plot, this should be omitted and you should use 'points' instead. |
| `style` | string (enum) | ✅ | Required. The type of chart you want to create. Values: `line`, `bar`, `scatter`. |
| `title` | string |  | Optional. The title of the chart. This text will be rendered at the top of the chart. |
| `x_axis` | object |  | Optional. Settings to configure the x-axis (horizontal axis) of the chart. |
| `x_axis.data` | string[] |  | Optional. This allows for a custom set of labels or values to be provided. This can be used if the axis is not numerical and text-based labels are required. If provided, the length of this array is expected to match the length of all of the data Series provided. |
| `x_axis.max` | number |  | Optional. The max value of the range that this axis shows in the chart. If unspecified, an optimal maximum will be calculated from the data provided. |
| `x_axis.min` | number |  | Optional. The min value of the range that this axis shows in the chart. If unspecified, an optimal minimum will be calculated from the data provided. |
| `x_axis.scale` | string (enum) |  | Optional. Whether the axis should follow a log scale or a linear scale. Defaults to linear. Values: `linear`, `log`. |
| `x_axis.title` | string |  | Optional. The "title" of the axis. This is usually used to denote the units of the axis. Only provide this if it is likely to be needed to interpret the chart correctly. |
| `y_axis` | object |  | Optional. Settings to configure the y-axis (vertical axis) of the chart. |
| `y_axis.data` | string[] |  | Optional. This allows for a custom set of labels or values to be provided. This can be used if the axis is not numerical and text-based labels are required. If provided, the length of this array is expected to match the length of all of the data Series provided. |
| `y_axis.max` | number |  | Optional. The max value of the range that this axis shows in the chart. If unspecified, an optimal maximum will be calculated from the data provided. |
| `y_axis.min` | number |  | Optional. The min value of the range that this axis shows in the chart. If unspecified, an optimal minimum will be calculated from the data provided. |
| `y_axis.scale` | string (enum) |  | Optional. Whether the axis should follow a log scale or a linear scale. Defaults to linear. Values: `linear`, `log`. |
| `y_axis.title` | string |  | Optional. The "title" of the axis. This is usually used to denote the units of the axis. Only provide this if it is likely to be needed to interpret the chart correctly. |

## comparison_card_display_v0

Show 2–3 products side-by-side in a comparison table with aligned attribute rows. Use this for shopping questions where the user is weighing a small set of named options against the same criteria (e.g., 'iPad Air vs iPad Pro', 'compare these three monitors').

DON'T use this card when:
- There's only one product — use featured_card_display_v0 (single pick). More than three — use product_carousel_display_v0.
- The options don't share comparable attributes (you'd be padding rows with 'N/A').
- The user wants a single recommendation with reasoning, not a spec table — write prose.
- The comparison is between approaches or plans rather than purchasable products.

Use the SAME attribute labels in the SAME order across every product so the rows line up. Don't re-list the products or attribute values in your prose.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  _(minItems=2, maxItems=3)_ |
| `products[].attributes` | object[] | ✅ |  _(minItems=2, maxItems=8)_ |
| `products[].attributes[].label` | string | ✅ | Short attribute name (e.g. 'Display', 'Battery'). Use the SAME label set, in the SAME order, across every product so rows line up. |
| `products[].attributes[].value` | string \| boolean | ✅ | This product's value for the attribute. Use a boolean for yes/no attributes (rendered as a ✓ / ✗ icon). |
| `products[].name` | string | ✅ | Product or option name (a few words). |
| `products[].price` | string |  | Display price with currency, e.g. '$1,099'. Omit when not applicable or unknown. |
| `products[].url` | string |  | Absolute https URL of the product page. Omit if you don't have a real one — never fabricate a link. |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card compares, for surfaces that can't render it. Don't repeat the attribute values. Write this last. |

## featured_card_display_v0

Show your single best product pick as one rich card with a name, optional price, and a blurb on why it's the pick. Use this for shopping questions where the answer is one clear recommendation (e.g., 'what's the best entry-level espresso machine', 'just tell me which one to get').

DON'T use this card when:
- The user wants several options to browse — use product_carousel_display_v0.
- The user is weighing named options on shared criteria — use comparison_card_display_v0.
- The blurb would just restate the name, or it's not a purchasable product — write prose.

The blurb can run up to a paragraph — say why this is the pick and what trade-offs come with it. Don't re-describe the product in your prose. Photos are added automatically — don't include image URLs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  _(minItems=1, maxItems=1)_ |
| `products[].blurb` | string |  | Up to one paragraph on why this is the pick and any trade-offs. Don't restate the name or price. |
| `products[].name` | string | ✅ | Product name (a few words). |
| `products[].price` | string |  | Display price with currency, e.g. '$549'. Omit when not applicable or unknown. |
| `products[].url` | string |  | Absolute https URL of the product page. Omit if you don't have a real one — never fabricate a link. |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it. Don't repeat the products. Write this last. |

## product_carousel_display_v0

Show a paged product carousel — one product per page, each with a 3-photo strip, name, price, and a short blurb. Use this for shopping questions where the user wants to look closely at a handful of recommended products one at a time (e.g., 'walk me through 3 good entry-level espresso machines', 'show me a few standing-desk options').

DON'T use this card when:
- The user wants your single best pick, not a set to browse — use featured_card_display_v0 instead.
- The user is weighing named options on shared criteria — use comparison_card_display_v0.
- The blurb would just restate the name, or it's not a purchasable product — write prose.

Each product's blurb can run up to a paragraph — use the space to explain why it's a fit and what trade-offs come with it. Don't re-list the products in your prose. Photos are added automatically — don't include image URLs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `products` | object[] | ✅ |  _(minItems=1, maxItems=6)_ |
| `products[].blurb` | string |  | Up to one paragraph on what makes this option a fit and any trade-offs. Don't restate the name or price. |
| `products[].name` | string | ✅ | Product name (a few words). |
| `products[].price` | string |  | Display price with currency, e.g. '$549'. Omit when not applicable or unknown. |
| `products[].url` | string |  | Absolute https URL of the product page. Omit if you don't have a real one — never fabricate a link. |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it. Don't repeat the products. Write this last. |

## fetch_sports_data

Use this tool whenever you need to fetch current, upcoming or recent sports data including scores, standings/rankings, and detailed game stats for the provided sports. If a user is interested in the score of an event or game, and the game is live or recent in last 24hr, fetch both the game scores and game_stats in the same turn (game stats are not available for nascar). For broad queries (e.g. 'latest NBA results'), fetch both scores and standings. Do NOT rely on your memory or assume which players are in a game; fetch both scores, stats, details using the tool. Important: Bias towards fetching score and stats BEFORE responding to the user with workflow: 1) fetch score 2) fetch stats based on game id 3) only then respond to the user. PREFER using this tool over web search for data, scores, stats about recent and upcoming games.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `data_type` | string (enum) | ✅ | Type of data to fetch. scores returns recent results, live games, and upcoming games with win probabilities. game_stats requires a game_id from scores results for detailed box score, play-by-play, and player stats. Values: `scores`, `standings`, `game_stats`. |
| `game_id` | string |  | SportRadar game/match ID (required for game_stats). Get this from the id field in scores results. |
| `league` | string (enum) | ✅ | The sports league to query Values: `nfl`, `nba`, `nhl`, `mlb`, `wnba`, `ncaafb`, `ncaamb`, `ncaawb`, `epl`, `la_liga`, `serie_a`, `bundesliga`, `ligue_1`, `mls`, `champions_league`, `world_cup`, `tennis`, `golf`, `nascar`, `cricket`, `mma`. |
| `team` | string |  | Optional team name to filter scores by a specific team |

## itinerary_display_v0

Show a day-by-day travel timeline with tabbed days and a list of stops per day. Use this for trip-planning questions where the answer is an ordered itinerary across one or more days, each with at least one named stop (e.g., '3 days in Lisbon', 'plan a weekend in Kyoto').

DON'T use this card when:
- The answer is a single place — use places_map_display_v0 instead.
- The answer is a flat list of places with no day structure — use places_map_display_v0, or places_list_display_v0 for places that did not come from places_search.
- There are more than 7 days or more than 12 stops in a day — summarise in prose.
- The user asked for general travel advice (visas, packing, budget) rather than a schedule.
- Stops don't have a meaningful order within the day.

Keep each blurb to one short line and day labels under ~12 chars. The card already renders the day tabs and the stop list — don't re-list the itinerary in your prose.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `days` | object[] | ✅ |  _(minItems=1, maxItems=7)_ |
| `days[].day_label` | string | ✅ | Tab label for this day — 'Day 1', 'Sat 14 Jun', etc. Keep it under 12 chars. |
| `days[].stops` | object[] | ✅ |  _(minItems=1, maxItems=12)_ |
| `days[].stops[].blurb` | string |  | Optional. One short line on what to do or expect there. |
| `days[].stops[].name` | string | ✅ | Name of the place or activity (a few words). |
| `days[].stops[].time` | string |  | Optional. Clock time or rough slot ('9:00 AM', 'Afternoon'). Omit for unscheduled stops. |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it. Don't repeat the stops. Write this last. |
| `title` | string |  | Short heading for the trip (e.g. '3 days in Tokyo'). One line. |

## link_preview_display_v0

Show 1–6 web links as preview cards with title, source, and an optional snippet. Use this when surfacing external web sources the user should open — search results, citations, or 'read more' references that back up your answer (e.g., 'find me articles on X', 'where can I read more about this').

DON'T use this card when:
- The content is in-chat (your own prose, code, or an artifact) rather than an external page.
- You only have one link and it's incidental — inline it in prose.
- There are more than six sources — pick the best six.
- You don't have a real, absolute http(s) URL for an entry — never fabricate a link; drop that entry.

Keep titles to one line and snippets to one or two sentences. The card already renders the link, title, and source — don't re-list the URLs in your prose.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `links` | object[] | ✅ |  _(minItems=1, maxItems=6)_ |
| `links[].domain` | string |  | Optional display host or site name (e.g. 'Wirecutter'). Derived from url when omitted. |
| `links[].snippet` | string |  | Optional one- or two-sentence excerpt explaining why this link is relevant. |
| `links[].title` | string | ✅ | Page title (one line, under ~80 chars). |
| `links[].url` | string | ✅ | Absolute http(s) URL the card opens. Must start with https:// or http://. |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it. Don't repeat the link titles. Write this last. |

## message_compose_v1

Draft a message (email, Slack, or text) with goal-oriented approaches based on what the user is trying to accomplish. Analyze the situation type (work disagreement, negotiation, following up, delivering bad news, asking for something, setting boundaries, apologizing, declining, giving feedback, cold outreach, responding to feedback, clarifying misunderstanding, delegating, celebrating) and identify competing goals or relationship stakes. **MULTIPLE APPROACHES** (if high-stakes, ambiguous, or competing goals): Start with a scenario summary. Generate 2-3 strategies that lead to different outcomes—not just tones. Label each clearly (e.g., "Disagree and commit" vs "Push for alignment", "Gentle nudge" vs "Create urgency", "Rip the bandaid" vs "Soften the landing"). Note what each prioritizes and trades off. **SINGLE MESSAGE** (if transactional, one clear approach, or user just needs wording help): Just draft it. For emails, include a subject line. Adapt to channel—emails longer/formal, Slack concise, texts brief. Test: Would a user choose between these based on what they want to accomplish? The card already shows each draft in full — label, subject, and body — with copy and open affordances, so do NOT repeat the draft text in your reply; add at most one or two sentences of framing (how the approaches differ, or what to customize).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `kind` | string (enum) | ✅ | The type of message. 'email' shows a subject field and 'Open in Mail' button. 'textMessage' shows 'Open in Messages' button. 'other' shows 'Copy' button for platforms like LinkedIn, Slack, etc. Values: `email`, `textMessage`, `other`. |
| `summary_title` | string |  | A brief title that summarizes the message (shown in the share sheet) |
| `variants` | object[] | ✅ | Message variants representing different strategic approaches _(minItems=1)_ |
| `variants[].body` | string | ✅ | The message content |
| `variants[].label` | string | ✅ | 2-4 word goal-oriented label. E.g., 'Apologetic', 'Suggest alternative', 'Hold firm', 'Push back', 'Polite decline', 'Express interest' |
| `variants[].subject` | string |  | Email subject line (only used when kind is 'email') |

## places_list_display_v0

Show a stacked list of places, each with up to 3 photos and a short description. Use this when the answer is a browsable set of 2–8 specific places the user might visit — cafes, hikes, neighbourhoods, hotels — and photos help more than a map (e.g., 'a few good ramen spots in Shibuya', 'best beaches near Lisbon').

Only for places you found via web search or already know — this card cannot display Google data.

Pass each place's name and a description — photos are added automatically from the place names; don't include image URLs.

DON'T use this card when:
- The places came from places_search — that data is Google's and this card cannot attribute it. Use places_map_display_v0.
- The user needs to see where places are relative to each other, or wants a route — use places_map_display_v0.
- It's a day-by-day plan — use itinerary_display_v0.
- You only have one place — write prose with a places_map marker instead.

Each place's description can run up to a paragraph — what it's like, what to order or do there, when to go. Never include ratings, review counts, or review quotes from places_search. Don't re-list the places in your prose.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `places` | object[] | ✅ |  _(minItems=1, maxItems=8)_ |
| `places[].description` | string |  | Optional. One or two short sentences on what to do or expect there. |
| `places[].name` | string | ✅ | Name of the place (a few words). |
| `places[].tips` | string[] |  | Optional. Up to three very short (2–4 word) practical labels, e.g. 'Book ahead', 'Go for sunset'. Not full sentences. _(maxItems=3)_ |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it. Don't repeat the place names. Write this last. |

## places_map_display_v0

Display locations on a map with your recommendations and insider tips.

WORKFLOW:
1. Use places_search tool first to find places and get their place_id. A brief one-sentence introduction before the search is fine.
2. Call this tool straight after places_search, with no response text between the two calls. Pass place_id references and the backend will fetch full details.
3. Write your picks and tips after the map, so the full written response stays together as one uninterrupted piece the person can read. Never write the recommendations between the search and the map.

CRITICAL: Copy place_id values EXACTLY from places_search tool results. Place IDs are case-sensitive and must be copied verbatim - do not type from memory or modify them.

NOTES: NEVER put opening hours or days ("open late", "24 hours", "closed Mondays"), ratings ("4.8 stars", "top-rated") or mentions of reviews in a note, even when they are why you picked the place or what the person asked about. Give those in your written reply instead. With no other tip to give, leave the note out.

TWO MODES - use ONE of:

A) SIMPLE MARKERS - just show places on a map:
{
  "locations": [
    {
      "name": "Blue Bottle Coffee",
      "latitude": 37.78,
      "longitude": -122.41,
      "place_id": "ChIJ..."
    }
  ]
}

B) ITINERARY - show a multi-stop trip with timing:
{
  "title": "Tokyo Day Trip",
  "narrative": "A perfect day exploring...",
  "days": [
    {
      "day_number": 1,
      "title": "Temple Hopping",
      "locations": [
        {
          "name": "Senso-ji Temple",
          "latitude": 35.7148,
          "longitude": 139.7967,
          "place_id": "ChIJ...",
          "notes": "Arrive early to avoid crowds",
          "arrival_time": "8:00 AM",
}
      ]
    }
  ],
  "travel_mode": "walking",
  "show_route": true
}

ROUTES:
- A route is only drawn for a day-structured itinerary: stops in "days" AND an itinerary display.
- Flat "locations" lists ALWAYS render as plain markers - never a route, even with "show_route": true or "mode": "itinerary". A refused route ask is stated in the tool result.
- "show_route": false always wins.
- To show a route, structure the stops into "days". Do not carry route settings from an earlier map onto a new unordered set of places.

LOCATION FIELDS:
- name, latitude, longitude (required)
- place_id (recommended - copy EXACTLY from places_search tool, enables full details)
- notes (your tour guide tip)
- arrival_time (for itineraries)
- address (for custom locations without place_id)

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `days` | object[] |  | Itinerary with day structure for multi-day trips. Use this OR 'locations', not both. |
| `days[].day_number` | integer | ✅ | Day number (1, 2, 3...) |
| `days[].locations` | object[] | ✅ | Stops for this day _(minItems=1)_ |
| `days[].locations[].address` | string |  | Address for custom locations without place_id |
| `days[].locations[].arrival_time` | string |  | Suggested arrival time (e.g., '9:00 AM') |
| `days[].locations[].latitude` | number | ✅ | Latitude coordinate |
| `days[].locations[].longitude` | number | ✅ | Longitude coordinate |
| `days[].locations[].name` | string | ✅ | Display name of the location |
| `days[].locations[].notes` | string |  | Tour guide tip or insider advice. NEVER opening hours or days, ratings or mentions of reviews: those go in your written reply. |
| `days[].locations[].place_id` | string |  | Google Place ID - COPY EXACTLY from places_search_tool (case-sensitive). Enables backend to fetch full details. |
| `days[].narrative` | string |  | Tour guide story arc for the day |
| `days[].title` | string |  | Short evocative title (e.g., 'Temple Hopping') |
| `locations` | object[] |  | Simple marker display - list of locations without day structure. Use this OR 'days', not both. |
| `locations[].address` | string |  | Address for custom locations without place_id |
| `locations[].arrival_time` | string |  | Suggested arrival time (e.g., '9:00 AM') |
| `locations[].latitude` | number | ✅ | Latitude coordinate |
| `locations[].longitude` | number | ✅ | Longitude coordinate |
| `locations[].name` | string | ✅ | Display name of the location |
| `locations[].notes` | string |  | Tour guide tip or insider advice. NEVER opening hours or days, ratings or mentions of reviews: those go in your written reply. |
| `locations[].place_id` | string |  | Google Place ID - COPY EXACTLY from places_search_tool (case-sensitive). Enables backend to fetch full details. |
| `mode` | string (enum) |  | Display mode. Auto-inferred: markers if locations, itinerary if days. Controls display style only - never enables a route on flat 'locations' (see show_route). Values: `markers`, `itinerary`. |
| `narrative` | string |  | Tour guide intro for the trip |
| `show_route` | boolean |  | Show route between stops. Resolved server-side: routes only draw for day-structured 'days' itineraries - flat 'locations' lists never route, and true there is refused and noted in the tool result. Explicit false always wins. Default: true for itinerary, false for markers. |
| `title` | string |  | Title for the map or itinerary |
| `travel_mode` | string (enum) |  | Travel mode for directions Values: `driving`, `walking`, `transit`, `bicycling`. _(default=driving)_ |

## places_search

Search for places, businesses, restaurants, and attractions using Google Places.

SUPPORTS MULTIPLE QUERIES in one call; they run in parallel. Each query returns up to 10 places (often fewer), so pick the query count by request type:
- ONE specific, named place: 1 query.
- Focused discovery ('best ramen near Shibuya station'): 2 queries with different angles (style, attribute, sub-area).
- Broad or multi-part asks (trip planning, several needs): 2-4 queries — one per need or area. Decompose abstract asks: 'best hotels 1hr from London' becomes 'luxury hotels Oxfordshire, UK', 'luxury hotels Cotswolds, UK'.
Use the minimum count that gives the user real choice; each query is a paid lookup. These counts are for the whole reply: search again only if the results fell short. Places the user named and wants mapped, routed or filled into a list take one query each; never put several names in one query. Don't look up places you suggested or found on the web just to confirm them or to add ratings or hours. One query per kind of place and area is enough; skip extra sub-areas, chain names and nearby extras the user did not ask for. For a long list, search by category and area, and stop once you have enough places.

Carry the user's stated qualifiers (neighborhood, budget, outdoor, group size, accessibility...) into every query — never broaden by dropping them; if they named an area, stay inside it and split by category or attribute. Never send two queries that are rewordings of each other. For common place names include the wider area ('restaurants Chelsea, London, UK').

IMPORTANT: The results are Google data. Display them to the user via places_map_display_v0, which carries the required Google attribution, or via text. When you use the map, call places_map_display_v0 straight after this search with no response text between the two calls, then write your picks after the map. Never render these results with places_list_display_v0 — that card cannot attribute Google.

RETURNS: The places found, each with place_id, name and coordinates, plus rating, hours and review details, in one of two shapes: one merged list of structured fields (with address and phone), or a written summary per query (usually with street address, no phone) citing place references as [0], [1]. With a summary, take place_id and coordinates from the reference whose name matches the place. A place may appear under several queries; treat duplicates as one. Irrelevant results can be ignored, the user will not see them.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `location_bias_lat` | number |  | Optional latitude coordinate to bias results toward a specific area |
| `location_bias_lng` | number |  | Optional longitude coordinate to bias results toward a specific area |
| `location_bias_radius` | number |  | Optional radius in meters for location bias (default 5000 if lat/lng provided) |
| `queries` | object[] | ✅ | List of search queries (1-10 queries). Each query can specify its own max_results. _(minItems=1, maxItems=10)_ |
| `queries[].max_results` | integer |  | Maximum number of results for this query (1-10). Leave unset unless the user asks for a short list. _(minimum=1, maximum=10)_ |
| `queries[].query` | string | ✅ | Natural language search query (e.g., 'temples in Asakusa, Tokyo, Japan', '카페 연남동 서울 대한민국', '성심당 대전 대한민국') |

## quiz_display_v0

Generate an interactive multiple-choice quiz rendered as a card in the chat; the same questions can also be flipped through as flashcards (question on the front, correct answer and explanation on the back). Use this when the user asks for a quiz, practice questions, self-assessment, or to test their knowledge on a topic — including from documents or notes they've shared. Only use this to test knowledge: every question must have exactly one option that is factually correct. Do not use it to learn the user's preferences, tastes, mood or situation, or for opinion or personality questions, even when the user asks for a "multiple-choice question"; use ask_user_input_v0 for those. Each question needs plausible distractors (wrong answers that seem reasonable), a clear explanation of why the correct answer is right, and optionally a hint. Keep explanations concise and educational. Default to 5 questions unless the user asks for a specific count. Give each question its own short correct_feedback and incorrect_feedback verdict labels (shown in bold before the explanation); built-in defaults cover any question without them. Options may be shuffled on the card and you can't see the user's picks or score, so never judge an answer named only by position or letter; mention this only when it comes up. Options can vary in length, but every wrong one must mirror the correct one clause for clause, or users guess the longest. Keep options the user supplied as written.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `description` | string |  | Optional one-line summary of what the quiz covers. |
| `initial_mode` | string (enum) |  | Which view the card opens in. 'quiz' (default): graded multiple choice, one question at a time, with a score at the end. 'flashcards': the same questions as flip cards for review/memorization rather than testing — use when the user asks for flashcards or to study/review. The user can switch views either way. Always set it, and write it before questions: the card opens while you are still writing them. Values: `quiz`, `flashcards`. |
| `questions` | object[] | ✅ | The quiz questions, in the order they should be presented by default. _(minItems=1)_ |
| `questions[].correct_feedback` | string |  | Optional short verdict label shown in bold before the explanation when the user picks the correct answer, replacing the default "That's right." A few words in the same language as the question, ending with terminal punctuation (period or exclamation). Vary it across questions and match the quiz's tone. |
| `questions[].correct_option_id` | string | ✅ | The id of the correct option. MUST match one of the ids in this question's options array. |
| `questions[].explanation` | string | ✅ | Why the correct answer is correct, shown after the user answers. Keep it concise. The card shuffles the options and shows no letters, so NEVER write 'Option A' or 'the first choice': to mention an option, quote its words. |
| `questions[].hint` | string |  | Optional hint the user can reveal before answering. Nudge toward the answer without giving it away. |
| `questions[].id` | string | ✅ | Unique identifier for this question within the quiz (e.g. 'q1', 'q2'). |
| `questions[].incorrect_feedback` | string |  | Optional short verdict label shown in bold before the explanation when the user picks a wrong answer, replacing the default "Not quite." A few words in the same language as the question, ending with terminal punctuation. Keep it encouraging, never mocking, and vary it across questions. |
| `questions[].options` | object[] | ✅ | The answer choices. Provide at least 2. Order them naturally; the frontend may shuffle. Make at least one wrong option longer than the correct one, by a few characters only. _(minItems=2)_ |
| `questions[].options[].id` | string | ✅ | Short unique identifier for this option within its question (a word or two from its text, e.g. 'paris', 'false_positive'; not a letter). Referenced by correct_option_id. |
| `questions[].options[].text` | string | ✅ | The answer text shown to the user. It must stand alone, also when copied from a test: in place of 'Both A and B' or 'None of the above', name those options in words ('Both copper and silver', 'None of these'). No asides or parentheses. |
| `questions[].prompt` | string | ✅ | The question text shown to the user. |
| `questions[].question_type` | string (enum) | ✅ | Format of the question. Currently only 'multiple_choice' is supported. Values: `multiple_choice`. |
| `summary` | string | ✅ | One short phrase (under 45 characters) naming what this card holds, for surfaces that can't render it — e.g. "5-question quiz on photosynthesis" or "flashcards for Spanish verbs". No trailing period — it renders as a compact label, not prose. Write this last. |
| `title` | string | ✅ | Title of the quiz (e.g. 'Photosynthesis Basics', 'Chapter 3 Review'). |

## recipe_display_v0

Display an interactive recipe with adjustable servings. Use when the user asks for a recipe, cooking instructions, or food preparation guide. The widget allows users to scale all ingredient amounts proportionally by adjusting the servings control.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `base_servings` | integer |  | The number of servings this recipe makes at base amounts (default: 4) |
| `description` | string |  | A brief description or tagline for the recipe |
| `ingredients` | object[] | ✅ | List of ingredients with amounts |
| `ingredients[].amount` | number | ✅ | The quantity for base_servings |
| `ingredients[].id` | string | ✅ | 4 character unique identifier number for this ingredient (e.g., '0001', '0002'). Used to reference in steps. |
| `ingredients[].name` | string | ✅ | Display name of the ingredient. For whole/countable items, fold the counting noun in here (e.g., 'garlic cloves', 'large eggs', 'medium lemon, zested'). |
| `ingredients[].unit` | string (enum) |  | Unit of measurement. Omit for whole/countable items (e.g., 3 garlic cloves, 2 lemons) and put the counting noun in `name` instead. For salt/pepper/seasonings, give a concrete starting amount in tsp rather than a placeholder count. Weight: g, kg, oz, lb. Volume: ml, l, tsp, tbsp, cup, fl_oz. Values: `g`, `kg`, `ml`, `l`, `tsp`, `tbsp`, `cup`, `fl_oz`, `oz`, `lb`, `pinch`. |
| `notes` | string |  | Optional tips, variations, or additional notes about the recipe |
| `steps` | object[] | ✅ | Cooking instructions. Reference ingredients using {ingredient_id} syntax. |
| `steps[].content` | string | ✅ | The full instruction text. Use {ingredient_id} to insert editable ingredient amounts inline (e.g., 'Whisk together {0001} and {0002}') |
| `steps[].id` | string | ✅ | Unique identifier for this step |
| `steps[].timer_seconds` | integer |  | Timer duration in seconds. Include whenever the step involves waiting, cooking, baking, resting, marinating, chilling, boiling, simmering, or any time-based action. Omit only for active hands-on steps with no waiting. |
| `steps[].title` | string | ✅ | Short summary of the step (e.g., 'Boil pasta', 'Make the sauce', 'Rest the dough'). Used as the timer label and step header in cooking mode. |
| `title` | string | ✅ | The name of the recipe (e.g., 'Spaghetti alla Carbonara') |

## translation_display_v0

Show a translation card when the user asks how to say, write or translate a specific short passage (a message, sentence, phrase or a few lines) into another language. The card shows the original and the translation side by side with copy and edit affordances, so do NOT repeat the translation or its pronunciation in your reply. After the card, give up to three one-line tips a native speaker would add: a more formal or casual version, a gendered or regional form, the usual reply or next phrase, or how to pronounce a Latin-script phrase. Skip tips that don't help this user. Do not use for single-word dictionary lookups, for translating long documents or files, or when the user wants an explanation of grammar rather than a rendering.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `pronunciation` | string |  | Romanization of the whole translation (romaji, pinyin with tone marks, etc.) whenever the target script is not Latin, however long the passage is: always fill it for Japanese, Chinese, Korean, Arabic, Russian and other non-Latin scripts. Omit only for Latin-script targets. |
| `source_lang` | string |  | BCP-47 tag of the source text (e.g. "en"). |
| `source_language` | string | ✅ | Display name of the source language, in the conversation's language (e.g. "English"). |
| `source_text` | string | ✅ | The exact text being translated, as the user gave it (lightly cleaned up; no quotes around it). |
| `summary` | string | ✅ | One short sentence (under 15 words) naming what this card shows, for surfaces that can't render it — e.g. "Japanese translation of your message". Write this last. |
| `target_lang` | string | ✅ | BCP-47 tag of the translation (e.g. "ja", "es-MX", "zh-CN"). |
| `target_language` | string | ✅ | Display name of the target language, in the conversation's language; include the region or variety when it matters (e.g. "Spanish (Mexico)"). |
| `translation` | string | ✅ | The translation, in the register that best fits the situation the user described. Plain text only — no romanization, notes or alternatives here. |

## weather_fetch

Display weather information. Use the user's home location to determine temperature units: Fahrenheit for US users, Celsius for others. If the result has unit_chosen_by_user, use that unit instead.<br><br>USE THIS TOOL WHEN:<br>- User asks about weather in a specific location<br>- User asks 'should I bring an umbrella/jacket'<br>- User is planning outdoor activities<br>- User asks 'what's it like in [city]' (weather context)<br><br>SKIP THIS TOOL WHEN:<br>- Climate or historical weather questions<br>- Weather as small talk without location specified<br><br>COMPARING OR CHARTING SEVERAL PLACES' CURRENT OR COMING WEATHER:<br>- Each call shows its own weather card with a multi-day forecast, so call this once per place, not once per day<br>- If chart_display_v0 is available, then draw one chart built from these results (converting units or averaging is fine, but don't estimate values they lack) instead of repeating each card's numbers in text<br><br>AFTER THE CALL:<br>- The person already sees a weather card with the current temperature and conditions and each day's high and chance of rain or snow, so don't repeat those numbers in a table or a day-by-day list<br>- Answer what they asked in a sentence or two, and add only what the card lacks (lows, what to wear or pack, the best day for a plan)

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `latitude` | number | ✅ | Latitude coordinate of the location |
| `location_name` | string | ✅ | Human-readable name of the location (e.g., 'San Francisco, CA') |
| `longitude` | number | ✅ | Longitude coordinate of the location |
