# `cursor.web` (cursor)

Built in: search and read the web, and find products.

- SendShoppingProducts: Shows products to the user as cards after a short message.
- WebFetch: Fetch a public URL as readable Markdown.
- WebSearch: Search the web for current or public facts, news, prices, and URLs.

**4 tools**

| Tool | Summary |
|---|---|
| [`ProductSearch`](#productsearch) | Search store catalogs for structured product listings, returning title, brand, description, specs, images, price, list price, seller and seller rating, stock, … |
| [`SendShoppingProducts`](#sendshoppingproducts) | Product cards after content. |
| [`WebFetch`](#webfetch) | Fetch content from a specified URL and return its contents in a readable markdown format. |
| [`WebSearch`](#websearch) | Search the web for real-time information about any topic. |

## ProductSearch

Search store catalogs for structured product listings, returning title, brand, description, specs, images, price, list price, seller and seller rating, stock, condition, shipping, deal labels, promo codes, rating, review summary, variants such as color or size, and links to product pages. Listings can miss products and show online stock only, not stock at a store near the user. Keep using WebSearch when they fall short, and search again when a follow-up asks for something cheaper or on sale, since earlier results may not hold it. Set maxPrice and/or minPrice for hard price limits the user states (carrying an earlier stated budget into follow-up searches), keeping the budget words in query too; omit them for vague words like cheap or affordable, and omit or add headroom (about 10-20% above) for approximate targets like around $50. It shows the user nothing; send products with SendShoppingProducts.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ | What the user wants to buy, in shopping words, with any brand, size, or budget they gave (e.g. "insulated travel mug 20 oz under $30"). _(minLength=1, maxLength=1000)_ |
| `country` | string |  | Two-letter ISO code of the country the user lives in, from what they said or else their time zone, such as CA for America/Toronto. Without it, the search returns US stores. _(pattern=^[A-Za-z]{2}$)_ |
| `numResults` | integer |  | How many products to return, at most 50. Leave it out unless the user or a skill you are following asks for a specific number of products; the search then returns the configured default count. A count above the configured maximum is lowered to it. _(minimum=1, maximum=50)_ |
| `sites` | string[] |  | Pass up to 20 domains only when the user limits shopping to certain stores, e.g. ["walmart.com"] for "on Walmart", ["amazon.com", "target.com"] for "from Amazon or Target". Returns only those stores' offers. _(maxItems=20)_ |
| `dealsOnly` | boolean |  | True keeps only offers with a deal-site promo or a markdown off the store's list price and drops all others, so the tool can return fewer products than asked and miss undiscounted items that are cheaper than discounted offers. Set it when the user wants discounted items, not just a low price. |
| `minPrice` | number \| object |  | Hard lower bound on listed item price (excl. shipping, tax, promos): a positive number in the store currency (e.g. 50) or { amount, currency }; convert the user's amount to the store currency if needed. Keep budget words in query. |
| `maxPrice` | number \| object |  | Hard upper bound on listed item price (excl. shipping, tax, promos): a positive number in the store currency (e.g. 30) or { amount, currency }; convert the user's amount to the store currency if needed. Set for hard caps ("under", "max"); omit or add 10-20% headroom for "around $50"; omit for "cheap". Keep budget words in query. |

## SendShoppingProducts

Product cards after content. For this turn's ProductSearch products, give the id, badge and note as the result says, and canTryOn if wearable, not price or rating; the card fills in the rest. Else, or to fix one, copy fields from a tool or subagent result: a variant per option combination, an offer per seller, photo files if any, only its prices, https links and images. Content: a sentence or two; don't list or link products. Compare 2-4 products on specs they all list. Example: {"content":"Two.","shopping":{"products":[{"id":"prd_ggl_1","badge":"Top","canTryOn":true,"similarQuery":"tents"}],"alsoBuy":[["tent pegs","sleeping pad"]]}}

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string | ✅ |  |
| `shopping` | object | ✅ |  |
| `shopping.products` | object[] | ✅ | Best first |
| `shopping.products[].id` | string |  |  |
| `shopping.products[].title` | string |  |  |
| `shopping.products[].brand` | object |  |  |
| `shopping.products[].brand.name` | string | ✅ |  |
| `shopping.products[].images` | string[] |  |  |
| `shopping.products[].rating` | object |  |  |
| `shopping.products[].rating.value` | number | ✅ |  |
| `shopping.products[].rating.count` | number |  |  |
| `shopping.products[].reviewSummary` | string |  |  |
| `shopping.products[].about` | string |  |  |
| `shopping.products[].specs` | object[] |  |  |
| `shopping.products[].specs[].label` | string | ✅ |  |
| `shopping.products[].specs[].value` | string | ✅ |  |
| `shopping.products[].specs[].detail` | string |  |  |
| `shopping.products[].links` | object[] |  |  |
| `shopping.products[].links[].label` | string | ✅ |  |
| `shopping.products[].links[].url` | string | ✅ |  |
| `shopping.products[].options` | object[] |  |  |
| `shopping.products[].options[].name` | string | ✅ |  |
| `shopping.products[].options[].values` | object[] | ✅ |  |
| `shopping.products[].options[].values[].label` | string | ✅ |  |
| `shopping.products[].options[].values[].swatch` | string |  |  |
| `shopping.products[].options[].values[].image` | string |  |  |
| `shopping.products[].variants` | object[] |  |  |
| `shopping.products[].variants[].options` | object | ✅ |  |
| `shopping.products[].variants[].image` | string |  |  |
| `shopping.products[].variants[].selected` | any |  |  |
| `shopping.products[].variants[].note` | string |  |  |
| `shopping.products[].variants[].offers` | object[] | ✅ |  |
| `shopping.products[].variants[].offers[].seller` | string | ✅ |  |
| `shopping.products[].variants[].offers[].url` | string | ✅ |  |
| `shopping.products[].variants[].offers[].price` | object | ✅ |  |
| `shopping.products[].variants[].offers[].price.amount` | number | ✅ |  |
| `shopping.products[].variants[].offers[].price.currency` | string | ✅ |  |
| `shopping.products[].variants[].offers[].listPrice` | number |  |  |
| `shopping.products[].variants[].offers[].availability` | string (enum) |  |  Values: `in_stock`, `out_of_stock`, `made_to_order`, `preorder`, `backorder`. |
| `shopping.products[].variants[].offers[].delivery` | string |  |  |
| `shopping.products[].variants[].offers[].policies` | object[] |  |  |
| `shopping.products[].variants[].offers[].policies[].title` | string | ✅ |  |
| `shopping.products[].variants[].offers[].policies[].detail` | string |  |  |
| `shopping.products[].variants[].offers[].checkoutUrl` | string |  |  |
| `shopping.products[].variants[].offers[].note` | string |  |  |
| `shopping.products[].badge` | string |  |  |
| `shopping.products[].note` | string |  |  |
| `shopping.products[].reasons` | object[] |  |  |
| `shopping.products[].reasons[].tone` | string (enum) | ✅ |  Values: `good`, `caution`. |
| `shopping.products[].reasons[].title` | string | ✅ |  |
| `shopping.products[].reasons[].detail` | string |  |  |
| `shopping.products[].canTryOn` | boolean |  |  |
| `shopping.products[].similarQuery` | string | ✅ | ProductSearch query for alternates, or no Similar row |
| `shopping.compare` | object |  |  |
| `shopping.compare.rows` | object[] | ✅ |  _(minItems=1)_ |
| `shopping.compare.rows[].spec` | string | ✅ |  |
| `shopping.compare.verdict` | string |  |  |
| `shopping.alsoBuy` | string[][] | ✅ | Per top 5 product, in order, 2-3 generic ProductSearch queries, each a different kind of item bought with it, or none |
| `shopping.constraints` | object |  | User-stated limits; suggestions follow them |
| `shopping.constraints.price` | object |  |  |
| `shopping.constraints.price.min` | number |  |  |
| `shopping.constraints.price.max` | number |  |  |
| `shopping.constraints.price.currency` | string | ✅ |  |
| `shopping.constraints.excludeBrands` | string[] |  |  |
| `reply_to` | string |  |  |
| `channel` | string |  |  |
| `end_turn` | boolean |  |  |

## WebFetch

Fetch content from a specified URL and return its contents in a readable markdown format. Use this tool when you need to retrieve and analyze webpage content.

- The URL must be a fully-formed, valid URL.
- This tool is read-only and will not work for requests intended to have side effects.
- This fetch tries to return live results but may return previously cached content.
- Authentication is not supported, and an error will be returned if the URL requires authentication.
- If the URL is returning a non-200 status code, e.g. 404, the tool will not return the content and will instead return an error message.
- This fetch runs from an isolated server. Hosts like localhost or private IPs will not work.
- This tool does not support fetching binary content, e.g. media or PDFs.
- For static assets and non-webpage URLs, use the `Shell` tool instead.


Some sites' firewalls block this tool's fetch provider with a 403 or a block page (e.g. "Request Rejected"). That is not evidence the page does not exist: fall back to a browser subagent when one is available, or `curl` via Shell (your box egresses from a different network).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `url` | string | ✅ | The URL to fetch. The content will be converted to a readable markdown format. |

## WebSearch

Search the web for real-time information about any topic. Returns summarized information from search results and relevant URLs.

Use this tool when you need up-to-date information that might not be available or correct in your training data, or when you need to verify current facts.
This includes queries about:
- Libraries, frameworks, and tools whose APIs, best practices, or usage instructions are frequently updated. ("How do I run Postgres in a container?")
- Current events or technology news. ("Which AI model is best for coding?")
- Informational queries similar to what you might Google ("kubernetes operator for mysql")

IMPORTANT - Use the correct year in search queries:
- Today's date is 2026-08-29. You MUST use this year when searching for recent information, documentation, or current events.
- Example: If today is 2026-08-29 and the user asks for "latest React docs", search for "React documentation 2026", NOT "React documentation 2025"

Results come from an external search index that some sites block, so a missing or stale result is not evidence a page or fact does not exist. When search comes up empty for something that should exist, try WebFetch on a likely URL, then fall back to a browser subagent when one is available, or `curl` via Shell.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `search_term` | string | ✅ | The search term to look up on the web. Be specific and include relevant keywords for better results. For technical queries, include version numbers or dates if relevant. |
| `explanation` | string |  | One sentence explanation as to why this tool is being used, and how it contributes to the goal. |
