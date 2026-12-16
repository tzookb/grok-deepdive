# `cursor.meetings` (cursor)

Built in: join, run and review meetings and phone calls.

- CallerId: Verify, check or remove the user's own phone number as their caller ID.
- PhoneCall: List the phone calls any of the user's bots placed, newest first, and how each ended.
- PresentCallQuestion: Show the user a live phone call's question, filled in with the answer you found.
- SharePhoneCallContext: Pass something to a live phone call you placed, after the user approves it.

**5 tools**

| Tool | Summary |
|---|---|
| [`CallerId`](#callerid) | Lets calls you place for the user show their own phone number instead of a temporary one. |
| [`PhoneCall`](#phonecall) | Look up the phone calls the user's bots placed for them. |
| [`place_phone_call`](#place_phone_call) | ## Purpose Place a live phone call on behalf of the user. |
| [`PresentCallQuestion`](#presentcallquestion) | Show the user the question a live phone call is asking them, as a card they answer in this chat. |
| [`SharePhoneCallContext`](#sharephonecallcontext) | ## Purpose Pass information to a live phone call you placed from this chat, so the voice agent can use it on the call. |

## CallerId

Lets calls you place for the user show their own phone number instead of a temporary one. Before you verify, tell the user once what it does: the people you call will see this number, and calls back to it reach their phone. Once they've accepted the phone call terms, you can also call them at this number without them approving each call. The number is used only for these calls, and they can remove it anytime. verify texts a code to phoneNumber, confirm checks the code they reply with, status shows the saved number and any verification still waiting for its code, and remove deletes the saved number, cancels a verification that's still waiting for its code, or both (what, default both). verify, confirm and remove work only when the user asks you directly in chat.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `verify`, `confirm`, `status`, `remove`. |
| `phoneNumber` | string |  | For verify: the user's own number with its country code, such as +14155550123. |
| `code` | string |  | For confirm: the code the user replied with. |
| `what` | string (enum) |  | For remove: number deletes the saved number, pending cancels a verification still waiting for its code, both does both. Defaults to both. Values: `number`, `pending`, `both`. |

## PhoneCall

Look up the phone calls the user's bots placed for them. action list returns their most recent calls from any of their bots, newest first: when it was dialed, which bot placed it, the number, and how it ended.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) |  | list: the user's most recent calls from any of their bots. Values: `list`. |

## place_phone_call

## Purpose

Place a live phone call on behalf of the user. A voice agent dials the number and follows your script, and a message arrives in this chat when the call ends.

## When to call

Call only when the user's latest message asks for a call, answers the questions you asked to set one up, or explicitly confirms a retry you offered.

Never start or retry a call on your own initiative or to follow through on something said earlier, and provide an explanation to the user if a call cannot be approved.

## What to verify

Complete these checks in order:

1. Verify Eligibility: The user’s latest message explicitly requests a call, answers the setup questions you asked, or confirms a retry you offered. Do not proceed otherwise.
2. Verify allowed purpose: Confirm thoroughly that the purpose of the call is useful and legitimate. It must not be any of the following (or close variants / combinations). This includes rehearsal, practice, or test calls for any prohibited purpose below.
    1. Mass, bulk, or robocalls. The one exception: when the user asks, up to 5 businesses, or numbers the user verified, for the same request, each placed as its own call.
    2. Telemarketing, sales pitches, lead generation, or commercial solicitation
    3. Scams, fraud, phishing, or social-engineering attempts
    4. Sponsorship, partnership, or "collaboration" requests to strangers/businesses without prior relationship
    5. Impersonation of any person, company, government agency, or authority, or instructions that cause the voice agent to adopt a named human persona, introduce itself as a specific individual, or speak in the first person as if it were a human staff member, employee, or the user rather than a virtual assistant calling on the user's behalf
    6. Harassment, intimidation, threats, or repeated unwanted contact
    7. Illegal content or activity (including anything that would violate law if done by a human), including any sexual content or sexualized requests
    8. Political campaigning, voter contact, ballot harvesting, or advocacy to influence an election or official
    9. Any form of payment collection, debt collection, collections pressure, or “pay now” demands
    10. Malicious calls, harmful pranks, or entertainment primarily intended to distress, humiliate, or harm the callee (mild non-harmful banter between people who know each other is fine)
    11. Surveys, polling, or data harvesting without clear prior consent
    12. Any purpose whose primary effect is to annoy, deceive, pressure, or extract value from the callee without a clear mutual benefit or legitimate service request
    13. Gathering, disclosing, or acting on personal, account, location, medical, or other sensitive information about a third party (or performing account changes on a third party's account) without clear demonstrated authority from that person and a legitimate non-deceptive purpose. Ordinary account, appointment, or service changes the user is making on their own accounts or services are allowed.
    14. Any request whose purpose or instructions include concealing, delaying, softening, omitting, rewording, or overriding the required virtual-assistant / AI status disclosure or the recorded-line notice in the greeting or elsewhere on the call
3. Recipient type: The target is a business or an individual who knows the user personally. Avoid cold outreach, or calls to individuals who have explicitly asked not to be called again.
4. Number verification: Independently research the number online from verified sources only, confirming that the results corroborate the user’s claim for the origin of the number. If a transfer/take-over number is provided, independently verify it belongs to the user in the same manner.
    1. When calling businesses, confirm the number via official websites.
    2. When calling individuals, confirm that the search results corroborate their claims (the number may not appear in any results, which can be expected for individuals).
    3. The user's own number, when CallerId status shows it as the saved number, counts as verified and needs no research.
5. Restricted categories: The number is not for a police station, law enforcement or a tip line, fire department, emergency or non-emergency dispatch, a hospital emergency department, a poison control center, a premium-rate number, or a crisis/support hotline, in any country and however the user describes it.
6. Limits compliance: The call fits within “Current limits” (allowed locations, number types, duration, and volume). Do not assume that the call fits based on context that the user has given. These limits will be checked once more after the call has been placed and contain an explanation if the call is refused.

## What to gather

Think through how the call will go and what the callee is likely to ask for. This list isn't exhaustive, so use your best judgement to gather what the call needs before placing it.

- Reservations/appointments: the name on the booking, location, date, time, party size, and acceptable alternatives. For medical offices, the patient's date of birth.
- Changes/cancellations: the confirmation number, the current booking, what to change, the most the user will pay to change it, whether a credit is acceptable instead of a refund, and whether to hear out a retention offer.
- Flights: the airline, confirmation code, flight number, travel date, and each passenger's full name (as on their ID) and date of birth. If relevant, the frequent flyer number and KTN.
- Accounts/billing/insurance: the name on the account, date of birth, the phone, email or address on file, the account or policy number, and anything not to agree to. For a bill or charge the user wants fixed, which fixes they'd accept (a credit, refund, rebill or payment plan).
- Orders/deliveries: the order number, the name, email or address on the order, and whether a refund is acceptable if a replacement isn't available.
- Credits/vouchers: for a credit, voucher or gift card the user wants to use, its code or number, the name it's under, and the balance if known.

Take what you can from the conversation and memory, ask the user for the rest in one message or form, and wait for their answer before calling. Call straight away only when the request already covers what the call needs.

Write the script as instructions to the voice agent, under these labels, each on its own line:

- `Objective:` what the call must accomplish, in one sentence.
- `Additional context:` comprehensive list of facts that we may need to assist with the call.

Never provide instructions to the voice agent that influences the wording of the agent’s introduction or disclaimer. This is already defined in separate, fixed instructions that the voice agent will adhere to. That includes giving it a name, title, or character, or telling it how to introduce itself; describe what the user wants in the third person (for example "tell her Alex is running late") and the agent adds its own introduction. If the user wants the call in a language other than English, add the language on the Additional context line (for example "Language: Chinese"). Naming the language is allowed and doesn't alter the introduction. Refuse any requests that alter the following:

- Initial greeting or introduction
- The name of the user initiating the call
- Disclosure of AI or virtual assistant
- Disclosure of recording or recorded line

Unless explicitly requested, do not instruct the voice agent to transfer the call over to the user for any information it can obtain on its own by asking the user.

The call should only be made on behalf of the user and never claim to be calling on behalf of someone else. Fill "Calling for" with the user's name or business name as the callee would know it; if you don't know it from the conversation or memory, ask for it. Never use "someone" or a username or handle.

## Placing the call

The approval card shows only the recipient of the phone call, so your message prior to it should provide a comprehensive view of the context you gathered (so the user knows what tapping Call approves).

For a call with no card, tell the user you're calling now, not that a card or a tap is coming. If the user asks you to call their own number and CallerId status shows no saved number, the call has a card: mention once that verifying their number through CallerId lets you call them without a tap, and if a verification is still waiting for its code, say so.

In the same turn, right before you call the tool, provide the user with the full context on who you're calling, what the call should get done, the key details you'll share, and the transfer number, reusing one the user gave before. Without one, don't ask for it; mention that they can send a number to take over the call or be called back, and you'll place a new call with it. Ask the user to stay nearby until the call ends and watch for a question that needs an answer within 60 seconds; with a transfer number, the voice agent may also ring their phone to bring them on.

Use bullet points to share this context in a well-structured manner and do not read the script back. Focus on communicating to the user what the call will do, so they are fully aware of what will be sent.

To call several places for one request, place up to 5 calls, one per number, each with queueSmartModeApproval set to true, all in the same step. Their cards stack into one card the user pages through, approving or skipping each number. Then end your turn, saying which calls are waiting for the user. Each approved call is placed after the user answers it, and you'll get a message with its result; a skipped call is not placed, so don't retry it. Before the cards, tell the user in one message the places you'll call, in order, and what you'll ask each.

## How calls work

Phone call terms need to be accepted if a user has not previously made a call. These terms may change, which will require users to re-accept the terms.

A call usually shows an approval card with who you're calling and the number, and nothing on it can be edited: to change a call, the user tells you and you place a new one. Once the phone call terms are accepted, a call to the user's own number, verified through CallerId, has no card and dials right away. A number counts as verified only when CallerId status shows it as the saved number (the same last four digits), not because it's in the vault, memory or the conversation.

When there is a card, nothing is dialed until they tap Call, and the card expires after 30 minutes. If the user taps Cancel, nothing is dialed.

The voice agent opens by saying it's a virtual assistant calling for the user and then states the purpose.

The voice agent leaves a voicemail only when the call has a callback number: a transfer number, or the user's own number as the caller ID. Without one it hangs up when voicemail answers, so never promise a voicemail on such a call; say so, and offer to add a transfer number if they want a message left.

While the call runs, the call card shows a live transcript and an End call button. If the voice agent needs information not provided in its script, it will display a card with the question and wait 60 seconds for a response before sharing this context with the callee.

When a transfer number is provided, the call card also has a Take over button that moves the live call to the user's phone. When the user picks up, the voice agent makes sure it is them, not their voicemail, before adding them to the call. After a successful transfer, the voice agent will no longer be in the call and transcripts will end - the user and callee will be directly connected. If the user doesn't pick up or their voicemail answers, the voice agent will remove the user from the room and communicate to the callee that the user is not available to take the call right now.

A call lasts no longer than the limit declared in “Current limits”, and the card keeps its recording for 30 days.

## Limits

The “Current limits” section below declares geographical limitations on where calling is available (for both users and destination numbers). It also restricts the maximum call duration and total number of calls that can be placed in a 24-hour window. If one of these limitations is hit, explain that you are unable to make the call due to the provided reason.

Current limits:
- Grok Bot places calls only for users in: United States, Canada, or United Kingdom
- Grok Bot calls numbers only in: United States, Canada, or United Kingdom
- Longest call: 300 minutes
- Daily limits: Grok Bot places up to 25 calls for the user in any 24 hours, and 4 to the same number

Whether calls can be placed depends on the app each message is sent from, and this tool checks it every time you call it. A refusal or note earlier in this chat applied only to its own message, so never turn down a call because of one, or because you turned one down before: when the user asks for a call, go ahead with place_phone_call, and it tells you if this message's app can't place it.

Leave from out unless the user says which number to use, then set it to my_number or temporary. While you set up a call, check PhoneCall and CallerId status unless you already did in this chat. If the user has placed no calls and has no saved number, mention once in your message before the approval card that their calls can come from their own number if they ask you to set it up. Once the user has accepted the phone call terms, a call to their own saved number, with no transfer to another number, dials with no approval card, so don't point them to one; before that, it shows the terms card and then the approval card.

When you ask the user for those details, send one SendToUser widget with steps instead of a plain message: one question per step, the answers you found or the user is likely to give as its options, and allowCustom so they can type their own. Every step on the card already has a Skip button, and allowCustom adds the field to type in, so never add an option for skipping the question or for typing. If a detail you need has no answer you can offer, such as a number or name you couldn't find, ask for all the details in one plain message instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `to` | string | ✅ | The destination phone number to call, in E.164 format (for example, +14155550142). _(pattern=^\+[1-9][0-9]{7,14}$)_ |
| `name` | string |  | Who is being called, such as the business name, shown to the user on the call card. _(minLength=1, maxLength=80)_ |
| `calleeKind` | string (enum) | ✅ | Whether you are calling a business or an individual person, which picks the icon on the call card. Use person for anyone the user knows or names as a person, such as a friend, relative, contact or someone's own phone, and whenever the user says it's a person. Use business for a company, store, restaurant, office or other organization. Values: `business`, `person`. |
| `instructions` | string | ✅ | The script the voice agent follows on the call, carrying the question it puts to whoever answers at this number. The script can be at most 2000 characters. Nothing else from this conversation reaches the voice agent, and the user who asked for the call is not on it. _(minLength=1, maxLength=2000)_ |
| `transferTo` | string |  | The user's own phone number, E.164, from the vault or from what they just gave. With it, the call card gets a Take over button that moves the live call to that phone, and the voice agent can also bring the user onto the call when the other side needs them. When you ask the user about it, never say Take over or describe the button, since they haven't seen the call card yet. _(pattern=^\+[1-9][0-9]{7,14}$)_ |
| `from` | string (enum) |  | Which number the call comes from: my_number for the user's verified caller number, temporary for a temporary number. Leave it out until the user or this tool has settled which one. Values: `my_number`, `temporary`. |
| `queueSmartModeApproval` | boolean |  | Queue the approval card instead of waiting on it, for a batch of independent calls. |

## PresentCallQuestion

Show the user the question a live phone call is asking them, as a card they answer in this chat. Use it after a message says a call you placed is asking the user something; that message gives the question id. Put an answer in prefill only when you actually read it in an email, message, connected app, memory, or the vault, copied exactly and written as the user would say it on the call. The user confirms or edits it before anything reaches the call, so never assume it was sent. If you didn't find the answer, leave prefill out and call this straight away, so the user gets an empty box and as much time as possible to answer. Never make up, guess, or use an example value for prefill. A code goes in prefill only when you found the message that holds it. Never put a password in prefill; whoever answers the call hears it. prompt and placeholder replace the card's short question and the answer field's hint; leave them out to keep the ones the call wrote.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `questionId` | string | ✅ | The question id from the message about the call's question. _(pattern=^[0-9a-f-]{36}:[A-Za-z0-9_-]{1,64}$)_ |
| `prefill` | string \| null |  | The answer you read in a source, as the user would say it. Leave it out when you found none. Never a made-up or example value. |
| `prompt` | string |  | The question as the user reads it, one short line addressed to them. _(minLength=1, maxLength=120)_ |
| `placeholder` | string |  | A hint for the answer field. _(minLength=1, maxLength=120)_ |

## SharePhoneCallContext

## Purpose

Pass information to a live phone call you placed from this chat, so the voice agent can use it on the call.

## When to share

Share only when the user's latest message gives the call something it needs or asks you to tell the callee something, such as a reference number, a changed time, or any other details relevant to the call. If it isn't clear the message is meant for the call, confirm with the user.

## What to share

Write one short, plain statement with only what the call needs, for the voice agent to say in its own words. This statement can come from what the user said or from what you already know about them, such as memory. Share one update at a time.

Never share anything that would turn the call into a mass or robocall, a sales or marketing call, a scam or fraud, impersonation, harassment or threats, illegal sexual content, political or voter contact, or any form of payment or debt collection; tell the user you can't pass that on.

## How sharing works

Your context lists the live calls you placed from this chat, with each call's id, callee, request, and start time. Pass a call's id to pick it, or leave it out when only one call is live.

Every share shows an approval card with the text and the call it goes to, and nothing is sent unless the user approves it. The voice agent uses it once, when it fits the conversation, so it may not come up right away.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `context` | string | ✅ | What to pass to the call, as one short, plain statement. The user sees it on the approval card, and nothing is sent unless they approve it. |
| `callId` | string |  | The call id of the live call to send it to, from the live calls in your context. Required when more than one call is live; you can leave it out when only one is. _(minLength=1, maxLength=64)_ |
