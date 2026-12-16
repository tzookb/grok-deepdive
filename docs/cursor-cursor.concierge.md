# `cursor.concierge` (cursor)

Built in: find places, book things, and check or cancel booked flights: restaurants, tables, flights, hotels and weather.

- ArrangeFlights: Arrange a flights card before showing it.
- CarRentalDetails: Show one car rental's terms, extras or opening hours as a card.
- CarRentalSearch: Search car rentals for a trip, before web search.
- FlightBookings: Read the user's in-chat flight bookings and airline credits, which can't be spent in this chat.
- FlightCancel: Check a managed flight booking's status or show a live refund quote cancel card.
- FlightChange: List the ways a flight booked here can change, then show the card whose tap makes the change.
- FlightDetails: Show the flight option the user picked, priced again, as a card.
- FlightSearch: Search real flights and fares for a trip, before web search. Run it yourself: no subagent has it.
- HotelDetails: Show one hotel's rooms and live rates, checked again, as a card.
- HotelSearch: Search hotels and live prices for a stay, before web search.
- PlacesCard: Show or curate places from searches, web pages, a browser, or a subagent on this card, not a list.
- PlacesSearch: Search Google Maps for places/hours; load restaurant-recommendations for food, bar, or cafe picks.
- SendReservation: Shows a restaurant card: what to look for, a table to approve before booking, or upcoming bookings.

**14 tools**

| Tool | Summary |
|---|---|
| [`ArrangeFlights`](#arrangeflights) | Arrange a flights card from FlightSearch before showing it: write its tabs, 1 to 4, each with a short name and the flights to list in order. |
| [`CarRentalDetails`](#carrentaldetails) | Check one car rental, to show as a card or to answer from in text when no card can be shown. |
| [`CarRentalSearch`](#carrentalsearch) | Search car rentals for a trip: where to pick up, when to pick up and drop off, and the driver's age. |
| [`FlightBookings`](#flightbookings) | Read the owner's flight bookings made through Grok Bot's built-in flight checkout with current status, confirmation codes, e-ticket numbers, formatted flight d… |
| [`FlightCancel`](#flightcancel) | Check the status of a managed flight booked through Grok Bot's built-in flight checkout (with a Grok Bot flight receipt or orderId) or quote cancelling it with… |
| [`FlightChange`](#flightchange) | Change the flights on a booking made through Grok Bot's built-in flight checkout. |
| [`FlightDetails`](#flightdetails) | Show the flight option the user picked as a Selected trip card: every flight, the fare rules, the current total for all travelers and how long that price is go… |
| [`FlightSearch`](#flightsearch) | Search real flights and fares. |
| [`HotelDetails`](#hoteldetails) | Check one hotel's rooms and live rates, to show as a card or to answer from in text when no card can be shown: each room's beds, what's included, when it's pai… |
| [`HotelSearch`](#hotelsearch) | Search hotels with live prices for a stay: where, check-in and check-out dates, and the guests. |
| [`PlacesCard`](#placescard) | Make a places card from places you gathered yourself (from web pages, a browser, a subagent's report, a connector, or what the user told you) or from place ids… |
| [`PlacesSearch`](#placessearch) | Search Google Maps for real places: cafes, bars, bakeries, shops, sights, services, restaurants, or one place by name. |
| [`SendReservation`](#sendreservation) | Send the user a restaurant card: brief, what you are about to look for; review, a table to confirm before booking; or booked, a card for each booked table. |
| [`WeatherForecast`](#weatherforecast) | Get a place's current conditions and forecast, up to 10 days ahead. |

## ArrangeFlights

Arrange a flights card from FlightSearch before showing it: write its tabs, 1 to 4, each with a short name and the flights to list in order. The first tab is named "Recommended", in the language of your reply: it opens and holds the flights you recommend, best first, the best few when the user stated no limit, and none of its flights goes in another tab. Add another tab only for flights that differ from the first tab's in a way the user would name, like another departure date, a stop or a cabin, and that break no limit the user stated. Flights that differ from the first tab's in no such way go in the first tab or stay off the card. On a two-leg trip, options with the same first flight are that flight's second-flight options and go in one tab, whatever day the second flight departs. It returns a new card id to list in SendToUser cards instead of the original.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `card` | string | ✅ | The card id a FlightSearch result gave. |
| `tabs` | object[] | ✅ | The card's tabs, in the order to show. _(minItems=1, maxItems=4)_ |
| `tabs[].label` | string | ✅ | The tab's name. Name the first tab "Recommended", in the language of your reply. Name each other tab in 1 to 3 words for what sets it apart, like "Leave Tuesday". Give each tab its own name. _(minLength=1, maxLength=24)_ |
| `tabs[].flights` | string[] | ✅ | Offer refs to list in this tab, in the order to show, like "a1". The tab shows the first 3 before a "More flights" button and, on a card with two or more tabs, its lowest total beside its name, so list the tab's cheapest flight in the first 3. _(minItems=1, maxItems=8)_ |

## CarRentalDetails

Check one car rental, to show as a card or to answer from in text when no card can be shown. For a rate, that's the total for the trip, mileage, cancellation, what's included, the conditions at the counter, and extras like another driver, protection or a child seat; for a rental location, it's the address, opening hours, phone and rating. Call it when the user picks a rental from CarRentalSearch results or asks about it, with that rental's ref; for a rental from an earlier search, also pass that search's card id. Match the rental by the company, model or place the user gives, and if their words fit more than one, ask which. To show it again, call it again for the same rental. A message ending in a <car_rental_detail_request> tag is the user tapping a rental on a card: call this with the tag's rentalRef. When it returns a card id, show the card by listing it in SendToUser cards, and it appears after your text; when it returns none, answer in text as the result says. Quote only the prices and terms this result gives.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `rentalRef` | string | ✅ | The ref (like "c2") of the rental the user picked, from CarRentalSearch, the rentalRef of a <car_rental_detail_request> tag, or the id on a "Car rental ref:" line. _(minLength=1, maxLength=128)_ |
| `card` | string |  | The card id of the CarRentalSearch results the ref is from. Leave it out for the latest results; pass it when the user picks from an earlier search. _(minLength=1, maxLength=128)_ |

## CarRentalSearch

Search car rentals for a trip: where to pick up, when to pick up and drop off, and the driver's age. Use it for car rental options instead of memory or web search. Search on your best guess: work out "this weekend" from today's date, use 10:00 for a time the user didn't give, and say what you assumed. Ask first only when you can't tell where or roughly when, and then ask just for that. The car goes back where it was picked up; one-way rentals aren't in it. Each result is either a rate, with a car and its price, or a rental location, with no car or price, and the result says which. To refresh the results, call it again for the same trip with refresh true. This never books or holds a car. It shows the user nothing: it returns the rentals and says how to answer: by showing a card, with refs like c1 and a card id, or in text when no card can be shown.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `place` | string | ✅ | Where to pick up the car, as the user said it: an airport code like SFO, an airport, or a city, neighborhood or address. Add the city to a name that could be in several ("Union Square, San Francisco"). _(minLength=1, maxLength=200)_ |
| `pickUpAt` | string | ✅ | Local time at the counter, YYYY-MM-DDTHH:MM. Use 10:00 when the user gave no time. |
| `dropOffAt` | string | ✅ | Local time the car goes back, YYYY-MM-DDTHH:MM, after pick-up. Use the pick-up time of day when the user gave no time. |
| `driverAge` | integer |  | The main driver's age at pick-up. Leave the default when the user didn't say. _(minimum=18, maximum=99)_ |
| `radiusKm` | integer |  | How far from place to look, in km. Leave it out at an airport to search the area around it, which can include branches off the airport; elsewhere it defaults to 10. _(minimum=1, maximum=10)_ |
| `residenceCountry` | string |  | The main driver's country of residence, as a two-letter ISO 3166-1 code like US or GB. Some rates depend on it. Fill it only when the user said where the driver lives or you clearly know it. Never infer it from the pick-up place, the trip or the user's language; leave it out otherwise. _(pattern=^[A-Z]{2}$)_ |
| `refresh` | boolean |  | true skips saved results. |

## FlightBookings

Read the owner's flight bookings made through Grok Bot's built-in flight checkout with current status, confirmation codes, e-ticket numbers, formatted flight dates with weekdays, and cancellation or refund details when available. Call this tool whenever the user asks about their flight bookings, confirmation code, ticket number, itinerary, or booking status. On any question about airline credits, including using one, call it with filter "credits" first, before asking which airline or searching flights: it lists the credits from flights cancelled here. A flight booked in this chat never uses an airline credit, even on the airline that issued it; the traveler uses a credit by booking directly with that airline. Copy formatted weekdays, dates, confirmation codes, ticket numbers, and amounts verbatim from the result.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `filter` | string (enum) |  | Which in-chat flight bookings to list. "active" (default) lists booked, pending, cancel-requested, and unconfirmed bookings; "all" also includes cancelled, failed, and action-required bookings; "credits" lists the airline credits from cancelled bookings, each with its code, traveler, expiry, penalty, and whether it is still unused. Values: `active`, `all`, `credits`. |
| `limit` | integer |  | Maximum number of bookings to return (1–20, default 10). _(minimum=1, maximum=20)_ |

## FlightCancel

Check the status of a managed flight booked through Grok Bot's built-in flight checkout (with a Grok Bot flight receipt or orderId) or quote cancelling it with the airline. This tool only covers managed bookings made through Grok Bot's built-in flight checkout — if a flight was booked via the browser or directly on an airline or travel site, help the user on the airline's website or with your browser/tools as normal. This tool never cancels a booking on its own: when action is "cancel", it fetches a live refund quote from the airline and shows a cancel confirmation card in the chat, then ends your turn. Nothing is cancelled until the user taps Cancel booking on that card. Always use the live refund quote this tool returns — never estimate refunds or quote static fare-rule penalties from earlier search results or receipts. When the user wants to change a managed flight, pick seats, add bags, or cancel a managed booking that cannot be cancelled in chat, use action "status" to retrieve the confirmation code and airline manage link.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) |  | Use "cancel" (default) to fetch a live refund quote and show the cancel confirmation card. Use "status" to check booking status or get the airline manage link without showing a cancel card. Values: `cancel`, `status`. |
| `orderId` | string |  | The order ID from the receipt or booking list, if known. _(minLength=1, maxLength=64)_ |
| `confirmationCode` | string |  | The airline confirmation code (booking reference / PNR), if known. _(minLength=1, maxLength=64)_ |

## FlightChange

Change the flights on a booking made through Grok Bot's built-in flight checkout. It takes two calls. First give the booking's Order ID as FlightBookings lists it, the journeys to take out, and the journeys wanted instead: the result lists each way the change can be made, numbered, with the new flights and what there is to pay or get back. Then, once you know which one the user wants, call again with the Order ID and that option's number: a card goes into the chat with the new flight and the amount to pay or get back, and one tap on it makes the change. Nothing is changed or charged before that tap, and the change posts its own result to the chat. It covers only bookings made here, not ones made on an airline's or travel site.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `orderId` | string | ✅ | The booking's Order ID, as FlightBookings prints it. _(minLength=1, maxLength=64)_ |
| `remove` | object[] |  | To list options: the journeys on the booking to take out. A journey is one direction of the trip, connections included, from its first airport to its last. _(minItems=1, maxItems=4)_ |
| `remove[].origin` | string | ✅ | Where the journey starts, as a three-letter IATA code. |
| `remove[].destination` | string | ✅ | Where the journey ends, as a three-letter IATA code. |
| `remove[].date` | string |  | The day it departs, YYYY-MM-DD. Only two journeys on the booking with the same ends need it. |
| `add` | object[] |  | To list options: the journeys to put in their place. _(minItems=1, maxItems=4)_ |
| `add[].origin` | string | ✅ | Where the new journey starts, as a three-letter IATA code. |
| `add[].destination` | string | ✅ | Where the new journey ends, as a three-letter IATA code. |
| `add[].date` | string | ✅ | The day it departs, YYYY-MM-DD. |
| `add[].cabin` | string (enum) |  | Unset keeps the cabin of the first journey taken out. Values: `economy`, `premium_economy`, `business`, `first`. |
| `option` | integer |  | To show the change card: the number of one option from this booking's last list. Leave out remove and add. _(minimum=1, maximum=99)_ |

## FlightDetails

Show the flight option the user picked as a Selected trip card: every flight, the fare rules, the current total for all travelers and how long that price is good, and where it's booked. Call it when the user asks to book or see a flight that matches exactly one option in the latest FlightSearch results, with that option's offer ref as offerRef. If their words fit more than one option, ask which. The card shows no refs, so never match a letter, number or position the user gives to one. This never books: when the user asks to book, from a flight card's Book button or in words, book the flight for them yourself as this result says, calling this first unless that flight's Selected trip card is already the latest card. When they ask to check this flight's price again, call it again for the same option.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `offerRef` | string | ✅ | The offer ref (like "a2") of the one option the user picked, or the offerRef a FlightDetails result gives. _(minLength=1, maxLength=128)_ |
| `card` | string |  | The card id of the FlightSearch results the ref is from. Leave it out for the latest results; pass it when the user picks from an earlier search. _(minLength=1, maxLength=128)_ |

## FlightSearch

Search real flights and fares. Use it for flight options, times, or prices instead of memory or web search. Name places as the user did; a city searches all its airports. Leave from where the user said, else their home airport or city in Memory; ask where from only when neither says. Missing the destination or dates you can't work out? Ask just for them, not saying you'll search. Else search now, stating assumed dates; variants only for what the user named or left open. Never set maxStops or airlines from Memory. Don't bring up where fares come from. If the user asks, say truthfully that they come from airline and booking partners, without naming any site or provider. It shows the user nothing; the result says how to answer.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `journeys` | object[] | ✅ | Legs in travel order (round trip = 2). Windows: local HH:MM. Optional leg cabin, maxStops, airlines override trip defaults. _(maxItems=4)_ |
| `journeys[].origin` | string | ✅ | City, metro, or airport; an airport searches only it. |
| `journeys[].destination` | string | ✅ |  |
| `journeys[].date` | string | ✅ | YYYY-MM-DD (origin local). |
| `journeys[].departWindow` | object |  |  |
| `journeys[].departWindow.earliest` | string |  |  |
| `journeys[].departWindow.latest` | string |  |  |
| `journeys[].arriveWindow` | object |  |  |
| `journeys[].arriveWindow.earliest` | string |  |  |
| `journeys[].arriveWindow.latest` | string |  |  |
| `journeys[].cabin` | string |  |  |
| `journeys[].maxStops` | integer |  |  _(minimum=0, maximum=2)_ |
| `journeys[].airlines` | object |  |  |
| `journeys[].airlines.include` | string[] |  |  |
| `journeys[].airlines.exclude` | string[] |  |  |
| `passengers` | object |  |  |
| `passengers.adults` | integer |  |  _(minimum=1, maximum=9)_ |
| `passengers.childAges` | integer[] |  | Seated children's ages; ask if unknown. _(maxItems=9)_ |
| `passengers.infantsOnLap` | integer |  | Lap infants under 2. _(minimum=0, maximum=9)_ |
| `cabin` | string (enum) |  |  Values: `economy`, `premium_economy`, `business`, `first`. |
| `maxStops` | integer |  |  _(minimum=0, maximum=2)_ |
| `airlines` | object |  | IATA codes. |
| `airlines.include` | string[] |  |  |
| `airlines.exclude` | string[] |  |  |
| `fareRules` | string (enum)[] |  | What every listed fare must include, bags per traveler. Unset, each option is the cheapest fare on its flights. |
| `sort` | string (enum) |  | Set only if cost or speed is the main ask. Values: `best`, `cheapest`, `fastest`. |
| `currency` | string |  | Currency the user thinks in, ISO code like "BRL". Judge from what they named, prices they wrote and where they live. |
| `refresh` | boolean |  | true skips saved results. |
| `variants` | object[] |  | Up to 3 extra searches changing one thing: dates (in leg order), stops ("any" lifts maxStops), airports (swaps leg 1), or cabin. |

## HotelDetails

Check one hotel's rooms and live rates, to show as a card or to answer from in text when no card can be shown: each room's beds, what's included, when it's paid, the cancellation terms, and the total for the stay. Call it when the user picks a hotel from HotelSearch results or asks about its rooms, prices or cancellation, with that hotel's ref. It checks the hotel for the dates of the card it's on however old that card is, so never tell the user a card or its button is too old. Match the hotel by the name the user gives, and if their words fit more than one, ask which. A message ending in a <hotel_detail_request> tag is the user tapping a hotel on a card: call this with the tag's hotelRef. This never books: when the user asks to book in any other message, book it for them yourself on the hotel's own site as this result says, calling this first unless that hotel's detail card is already the latest card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `hotelRef` | string | ✅ | The ref (like "h2") of the hotel the user picked, from HotelSearch, or the hotelRef of a <hotel_detail_request> tag. _(minLength=1, maxLength=128)_ |
| `card` | string |  | The card id of the HotelSearch results the ref is from. Leave it out for the latest results; when the user picks from an earlier search, pass the card id that search gave you, and leave it out if it gave none. _(minLength=1, maxLength=128)_ |

## HotelSearch

Search hotels with live prices for a stay: where, check-in and check-out dates, and the guests. Use it for hotel options or prices instead of memory, and before web search; vacation rentals and sites the user names aren't in it. Search on your best guess and say what you assumed. Ask first only when you can't tell where they're going or roughly when, and then ask just for that. This never books or holds a room. It shows the user nothing; the result says how to answer.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `place` | string | ✅ | Where to stay, as the user said it. Add the city to a name that could be in several ("Union Square, San Francisco"). _(minLength=1, maxLength=200)_ |
| `checkIn` | string | ✅ | YYYY-MM-DD. |
| `checkOut` | string | ✅ | YYYY-MM-DD, the day they leave. |
| `adults` | integer |  |  _(minimum=1, maximum=16)_ |
| `childAges` | integer[] |  | Each child's age at check-in; ask for any you don't know. _(maxItems=8)_ |
| `rooms` | integer |  |  _(minimum=1, maximum=8)_ |
| `radiusKm` | integer |  | How far from place to look, in km. Defaults to 5; widen it for a whole city or a rural area. _(minimum=1, maximum=50)_ |
| `budget` | object |  | Only a budget the user gave, in whole units of its currency. |
| `budget.maxPerNight` | number |  | For one night of all the rooms together; with several rooms, multiply a per-room budget by rooms. _(maximum=1000000000000)_ |
| `budget.maxTotal` | number |  | For the whole stay and every room. _(maximum=1000000000000)_ |
| `budget.currency` | string |  | The budget's currency as an ISO 4217 code, when it isn't the top-level currency. _(pattern=^[A-Z]{3}$)_ |
| `currency` | string |  | The currency the user thinks in, as an ISO 4217 code. Leave it out when you can't tell. _(pattern=^[A-Z]{3}$)_ |
| `freeCancellationOnly` | boolean |  | true when the user needs free cancellation. |
| `refresh` | boolean |  | true skips saved results. |

## PlacesCard

Make a places card from places you gathered yourself (from web pages, a browser, a subagent's report, a connector, or what the user told you) or from place ids returned by this turn's places search. Whenever you recommend or list specific places—such as restaurants, cafes, bars, shops, museums, parks, landmarks, gyms, clinics, hotels, venues, or services—show them on a places card instead of item lines or a plain list. A places search's results already come with their own card, so pass { id, note } entries when curating across searches or combining search results with gathered places (preserving their verified photos, ratings, hours, phone, and links). For each gathered place, fill in every verified field your sources give and leave out any field your sources don't give instead of guessing. Shows nothing itself: returns a card id and says how to show the card.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `places` | object[] | ✅ | In display order: up to 10 when adding gathered places, or up to 20 when every entry is a search place id; put any others in message text |

## PlacesSearch

Search Google Maps for real places: cafes, bars, bakeries, shops, sights, services, restaurants, or one place by name. Call it whenever the user wants somewhere to go, or a place's address, hours, rating, or price, instead of answering from memory. For restaurant, bar, cafe, bakery, or dessert recommendations (where to eat or drink, dinner, cocktails, wine bars, coffee shops, bakeries), load the `restaurant-recommendations` skill first—it pairs PlacesSearch with editorial taste curation and booking help for sit-down spots; call PlacesSearch directly for non-food/drink places or one place's address, hours, rating, or price. For places near the user, pass latitude and longitude only when you know where they are; otherwise name the area in query, or leave it out and results may lean toward the user's general area. It shows the user nothing: it returns each place's details and a card id. Show the card, by listing its id in SendToUser cards, when the places answer the question; it appears after your text. When a place only comes up in passing, name it in a sentence and show no card. A card you showed stays in the conversation, so answer follow-ups about those places from that result and refer the user to the card above. To narrow or widen the search, call it again and show only the card that answers the question.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ | A short search phrase: the kind of place and the area ("museums in Kyoto", "gyms near me", "hardware store in Brooklyn", "ramen in Shibuya"), or one place's name and city. _(minLength=1, maxLength=256)_ |
| `subject` | string |  | query without the area: only the kind of place ("museums" for "museums in Kyoto", "gyms" for "gyms near me", "tacos" for "tacos in the Mission"), or the place's name when the user asks about one place. Always pass it; the user can search for it again wherever they move the map. _(maxLength=256)_ |
| `latitude` | number |  | Only when you know where the user is right now; pass longitude with it. _(minimum=-90, maximum=90)_ |
| `longitude` | number |  | Pass with latitude. _(minimum=-180, maximum=180)_ |
| `openNow` | boolean |  | true only when the user wants places that are open right now ("pharmacy open now", "coffee open now"). Never when they ask whether one named place is open: the search filters out places listed as closed, so a closed one would look missing. A result can still come back labeled closed. |

## SendReservation

Send the user a restaurant card: brief, what you are about to look for; review, a table to confirm before booking; or booked, a card for each booked table. Use review or booked only when the booking's own tool shows none. Other fields work as in SendToUser.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string |  | One sentence before booked or brief; never with review |
| `review` | object |  | The table to confirm, sent alone, as a card with Reserve and Cancel buttons. Sending it ends your turn; the user's tap arrives as the next message |
| `review.restaurant` | string | ✅ |  |
| `review.date` | string | ✅ | The restaurant's local date, YYYY-MM-DD |
| `review.time` | string | ✅ | The restaurant's local time, 24-hour HH:MM |
| `review.partySize` | integer | ✅ |  |
| `review.table` | string |  | Where the party would sit, when the restaurant names it |
| `review.note` | string |  |  |
| `review.guest` | object |  | Who the table is for, as the user gave it: shown on the card for them to approve |
| `review.guest.firstName` | string | ✅ |  |
| `review.guest.lastName` | string | ✅ |  |
| `review.guest.email` | string | ✅ |  |
| `review.guest.phone` | object | ✅ |  |
| `review.guest.phone.number` | string | ✅ |  |
| `review.guest.phone.country` | string | ✅ | The phone's two-letter country, like US, not +1 |
| `booked` | object[] |  | Booked tables, soonest first, up to 10. List a table you booked only after the booking's result or its page after submitting states it is confirmed, booked or reserved, not only held or pending. When the user asks what reservations they have, list in one call the upcoming confirmed ones their email, calendar or reservation accounts show; mention cancelled, pending or past ones in text, not here. confirmationNumber is the booking's own code; leave it out when there is none |
| `booked[].restaurant` | string | ✅ |  |
| `booked[].date` | string | ✅ | The restaurant's local date, YYYY-MM-DD |
| `booked[].time` | string | ✅ | The restaurant's local time, 24-hour HH:MM |
| `booked[].partySize` | integer | ✅ |  |
| `booked[].confirmationNumber` | string |  |  |
| `booked[].table` | string |  | Where the party sits, when the booking names it |
| `booked[].note` | string |  |  |
| `brief` | object |  | What you are about to look for, sent with content before any search. At least two fields, each only what the user said or clearly implied; leave the rest out. Your turn goes on after it |
| `brief.where` | string |  | The area, neighborhood or restaurant the user said or clearly implied |
| `brief.when` | string |  | The day and time the user said or clearly implied, like Friday around 7:30 |
| `brief.partySize` | integer |  | How many people, from 1 to 99 |
| `brief.vibe` | string |  | Cuisine, mood or occasion, in a few words |
| `reply_to` | string |  |  |
| `channel` | string |  |  |
| `task_id` | string |  |  |
| `end_turn` | boolean |  |  |

## WeatherForecast

Get a place's current conditions and forecast, up to 10 days ahead. Call it for any weather question instead of guessing. It shows the user nothing: it returns a summary and a card id. List the id in SendToUser cards only when the user asked about the weather; when the weather only informs something broader (a plan, a trip, what to wear), mention what matters in a sentence and show no card. A card you showed stays in the conversation, so answer follow-ups about those forecasts from that result and refer the user to the card above. Call it again when the user asks about another place, a day that result doesn't cover, or conditions now after time has passed, since a result's current conditions don't update. One place per call; show only the cards that answer the question.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `location` | string |  | City or place, plus state or country if ambiguous. Omit for the user's location. _(maxLength=200)_ |
| `latitude` | number |  | Only for weather where the user is; pass longitude with it. _(minimum=-90, maximum=90)_ |
| `longitude` | number |  | Pass with latitude. _(minimum=-180, maximum=180)_ |
| `focus` | string (enum) |  | "precipitation" or "snowfall" for rain or snow questions. Values: `none`, `precipitation`, `snowfall`. |
| `specific_date` | string |  | "now" for current conditions only; "tonight" for the place's hours until sunrise; "today", "tomorrow", a weekday or YYYY-MM-DD for one day with hours. Omit for several days, such as this week, the weekend or the next few days. _(maxLength=40)_ |
| `scale` | string (enum) |  | "auto" is the place's local unit; set one only if the user names it. Values: `auto`, `celsius`, `fahrenheit`. |
