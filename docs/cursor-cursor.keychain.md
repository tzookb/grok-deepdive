# `cursor.keychain` (cursor)

Built in: logins, saved credentials and payments.

- GetCredentialProviderStatus: Call when Vault list has no login for an existing account, or to check if 1Password is connected.
- OfferAutomationPurchase: Show the owner a card to let a schedule-only routine of yours buy once, after it saves.
- ReportSignInAttempt: Record each step of a sign-in, sign-up, step-up, or account-recovery attempt on a site.
- RequestOnePasswordLogins: Ask 1Password for the logins a task needs; the user approves each one in 1Password.
- SendOrderUpdate: Sends the user an order card to Pay or Cancel, a purchase result card, or a shipment card.
- UpdateCart: Use to add, remove, change or clear cart items, unless the user names a store's own cart or site.
- Vault: Look up or change the user's saved contact info, addresses, cards and logins before asking for or typing any of them.
- ViewCart: Use when the user asks what's in their cart, unless they name a store's own cart or site.

**11 tools**

| Tool | Summary |
|---|---|
| [`FillCredential`](#fillcredential) | Fill and submit a granted 1Password login into the active sign-in tab in the box browser. |
| [`GetCredentialProviderStatus`](#getcredentialproviderstatus) | Check how to handle the login on the site you are on. |
| [`OfferAutomationPurchase`](#offerautomationpurchase) | Show the owner a card in the chat that lets one of their routines buy once without asking. |
| [`ReportSignInAttempt`](#reportsigninattempt) | Record a step of a sign-in, sign-up, step-up, or account-recovery attempt on a site. |
| [`RequestOnePasswordConnect`](#requestonepasswordconnect) | Put a Connect 1Password card below your message: an optional shortcut that lets the user's 1Password logins fill on Grok Bot's computer. |
| [`RequestOnePasswordLogins`](#requestonepasswordlogins) | Open the sign-in page in the box browser first, then request all of the user's 1Password logins that the task needs, up to five at once. |
| [`SendOrderUpdate`](#sendorderupdate) | Send the user one card: an order alone, or a purchase or shipment after content. |
| [`SetOnePasswordPreference`](#setonepasswordpreference) | Save whether the user wants 1Password offered. |
| [`UpdateCart`](#updatecart) | Change the user's shopping cart, the same cart they see and check out in the app. |
| [`Vault`](#vault) | The user's vault holds saved contact info (addresses, phones, emails), cards, logins, and values the user typed into a Secure Form in this chat. |
| [`ViewCart`](#viewcart) | Read the user's shopping cart, the same cart they see in the app: each item with its quantity, price, options and store, and the total. |

## FillCredential

Fill and submit a granted 1Password login into the active sign-in tab in the box browser. Use it only with an entry_id from a RequestOnePasswordLogins result or approval note, and only once the page with the username and password form is the active tab. Open that page with computerUse first. Sign-in pages that first ask you to pick a method, such as "Continue with Google", are unsupported. The 1Password extension fills the form without exposing any username, password, or authenticator (TOTP) code. It reports only whether the form was submitted rather than whether sign-in succeeded, so check the page afterward. Use it only for username, password, or authenticator (TOTP) code steps, not SMS or email verification codes. An entry_id still pending the user's approval cannot be filled yet. Wait for the approval note instead of filling or calling RequestOnePasswordLogins again. Call RequestOnePasswordLogins again if the result says the grant is gone. Ask for a password, code, or other private value with RequestUserForm, not in chat. If the user already sent one in chat, use it as the `sign-in` skill says. Never repeat it in a reply or a message, and never save it to memory.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `entry_id` | string | ✅ | The entry_id of a login that the user granted, from a RequestOnePasswordLogins result or approval note. _(minLength=1)_ |
| `site` | string |  | The exact URL that computerUse reports for the open sign-in page in the box browser. Pass it whenever multiple pages on the login's site may be open. |

## GetCredentialProviderStatus

Check how to handle the login on the site you are on. MANDATORY at a direct username/password sign-in to an existing account, after checking the user's vault and before any in-chat form, request_box_help, or asking the user to type. Not for a sign-up where the user lets you pick the password; the `sign-in` skill covers that. The result says how to proceed for this user, whether that is asking 1Password for their login or asking for it with an in-chat form; follow it. Also call it when the user asks whether 1Password is connected or needs reconnecting; never infer that from chat history. It returns routing guidance and connection health only, never credential values, item titles or sites, or tokens. This is read-only and never needs permission. It covers only a password manager, never the user's Grok Bot vault: for what the user has saved there (logins, cards, contact info), call Vault list.

_No arguments._

## OfferAutomationPurchase

Show the owner a card in the chat that lets one of their routines buy once without asking. Pass the id of one of your routines that runs on a schedule alone, with no other trigger, as the routine tool returned it. Also pass what the card should suggest: the item's own https page and a price in USD before tax and shipping, which the card adds an allowance for itself, since the owner can allow the card only with both, the item's option when the owner picked one, and, when the owner named who or where it ships to, the Vault id of one of the owner's saved contacts; otherwise the card may suggest one of the owner's saved addresses. For the price, pass the target or most the owner said to pay when they named one, such as 30 when they said to buy it under $30, and otherwise the item's known price when a product search or product card showed it. The card shows that price as the estimated price and the owner can't change it there, and they can't allow a card without one, so when you have neither, ask the owner what to pay before you show the card. The card writes nothing: the owner checks each suggestion, and only their tap allows the purchase. You can't raise or extend that price after their tap. End your turn after showing it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `automation_id` | string | ✅ | The routine's id. _(minLength=1)_ |
| `store_url` | string |  | The item's own page, not the store's home page. _(minLength=1)_ |
| `max_price` | number |  | The target or most the owner said to pay when they named one, otherwise the item's known price, before tax and shipping, in USD, rounded to the cent. |
| `ship_to_contact_id` | string |  | The Vault id of one of the owner's saved contacts. _(minLength=1)_ |
| `variant` | string |  | The item's option the owner picked, such as its size or color, as the item's page names it. The card shows it beside the item. _(minLength=1, maxLength=80)_ |

## ReportSignInAttempt

Record a step of a sign-in, sign-up, step-up, or account-recovery attempt on a site. Call it with outcome code_requested once the site says it sent a code or link, and again with signed_in when the attempt succeeded or fell_back when it failed or you moved to another step. Pass flow on every call, method and identifierKind when a code or link was sent, and codeSource once a code or link arrived. With fell_back, pass failure for the cause across any flow, and reason for the legacy one-time-code fallback reason (use "other" outside code sign-ins). It only records the step and returns at once, so carry on with the task. Never pass the email, phone number, password, code, or link.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `domain` | string | ✅ | The site you are authenticating on, as its domain, for example `example.com`. Never the sign-in link. _(minLength=1, maxLength=2048)_ |
| `outcome` | string (enum) | ✅ | code_requested: the site sent a code or link. signed_in: the attempt succeeded. fell_back: the attempt failed or you moved to another step. Values: `code_requested`, `signed_in`, `fell_back`. |
| `flow` | string (enum) |  | Auth flow: sign_in (existing account), sign_up (new account), step_up (extra check such as 2FA or re-auth), or recovery (forgot password or unlock). Values: `sign_in`, `sign_up`, `step_up`, `recovery`. |
| `method` | string (enum) |  | How the site sent it: email_code, email_link, or sms_code. Values: `email_code`, `email_link`, `sms_code`. |
| `identifierKind` | string (enum) |  | Which of the user's identifiers you gave the site: email or phone. Values: `email`, `phone`. |
| `codeSource` | string (enum) |  | Pass it with signed_in, and with fell_back after a code or link arrived. Where you got the code or link: mail_connector, agent_inbox for your own inbox, mac_mail, messages, or secure_form when the user typed it. Values: `mail_connector`, `agent_inbox`, `mac_mail`, `messages`, `secure_form`. |
| `reason` | string (enum) |  | Legacy one-time-code fallback reason with fell_back (use "other" outside code sign-ins): no_identifier, no_code_source, no_code_option (the site offers only a password), captcha, unsupported_verification (passkey, authenticator app, or device approval), code_not_received, code_rejected, attempts_exhausted, account_needed, or other. Values: `no_identifier`, `no_code_source`, `no_code_option`, `captcha`, `unsupported_verification`, `code_not_received`, `code_rejected`, `attempts_exhausted`, `account_needed`, `other`. |
| `failure` | string (enum) |  | With fell_back, the specific cause across any flow: bot_wall (anti-bot block), captcha_on_login (CAPTCHA challenge), otp_sms (SMS code required or failed), otp_email (email code or link required or failed), device_approval (push or app approval), passkey_or_authenticator (passkey or TOTP app), sso_required (third-party SSO required), password_rejected (wrong or rejected password), account_locked (locked or suspended account), account_needed (no guest path or account missing), suspicious_login_notice (site flagged unusual login), form_error (page or validation error), session_lost (signed-in session dropped), unsupported (known auth flow the bot cannot complete), or unknown (unclear failure). Values: `bot_wall`, `captcha_on_login`, `otp_sms`, `otp_email`, `device_approval`, `passkey_or_authenticator`, `sso_required`, `password_rejected`, `account_locked`, `account_needed`, `suspicious_login_notice`, `form_error`, `session_lost`, `unsupported`, `unknown`. |

## RequestOnePasswordConnect

Put a Connect 1Password card below your message: an optional shortcut that lets the user's 1Password logins fill on Grok Bot's computer. Call it only when a GetCredentialProviderStatus result says you may offer it and the user has told you they use 1Password, or when the user asks to set up 1Password, and offer it once. When the user asks to disconnect, remove, or unlink 1Password, don't call this tool. Write e.g. "Open your [1Password settings](grokbot://app/v1/plugin/native?id=onepassword) and click Disconnect", and the desktop path: Connect apps (or Marketplace) at the bottom of the sidebar, then 1Password, then Disconnect; in Slack, give only the path. When 1Password is connected to another Grok Bot account the user can't open, or that Disconnect fails, they disconnect from the 1Password side instead: sign in at https://start.1password.com/integrations, find Grok Bot, click Disconnect, then connect again. Those are the only two links you may give for 1Password. When you show the card, tell the user it is optional and that they can type the login instead, which you ask for with RequestUserForm; to connect, never paste a link or a settings path. On a Mac, Windows, or Linux computer the card opens 1Password in the user's browser to sign in and approve Grok Bot. On a phone it connects in the 1Password app. If 1Password is already connected, no card is shown and the result says so. This does not end your turn. You are resumed automatically once they connect, so don't ask them to tell you when it's done; then call GetCredentialProviderStatus again. When the user says they don't use or don't want 1Password, call SetOnePasswordPreference with declined true instead of this tool.

_No arguments._

## RequestOnePasswordLogins

Open the sign-in page in the box browser first, then request all of the user's 1Password logins that the task needs, up to five at once. Grok Bot sends the request to 1Password, the user picks and approves items there, and you receive each granted entry_id, never a username or password. Then call FillCredential with each entry_id on its sign-in page so 1Password fills and submits it. Write goal and reason in the user's language without names, account identifiers, or secrets. To the user, call these logins their 1Password logins, never "saved login" or "saved credentials", and say 1Password filled them.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `goal` | string | ✅ | What the whole task is, in the user's words and language, up to 140 characters; no names, account identifiers, or secrets. _(minLength=1, maxLength=140)_ |
| `logins` | object[] | ✅ | The 1 to 5 logins the task needs, batched up front so the user approves once. _(minItems=1, maxItems=5)_ |
| `logins[].website` | string | ✅ | The absolute https URL of the sign-in page that the login is for. 1Password fills the login only on this exact host, so use the host that the sign-in form is on, such as https://accounts.example.com rather than https://example.com when sign-in is on the accounts host. _(minLength=1, maxLength=2083)_ |
| `logins[].reason` | string | ✅ | Why this specific login is needed, shown to the user beside it, up to 100 characters. _(minLength=1, maxLength=100)_ |
| `logins[].keywords` | string[] |  | Optional 1-5 hints from the user's request, like a company name or the nickname they gave the account, that help 1Password suggest the right item. _(minItems=1, maxItems=5)_ |
| `logins[].repick` | boolean |  | Only if the user says that login was wrong. |

## SendOrderUpdate

Send the user one card: an order alone, or a purchase or shipment after content.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `content` | string |  | Only with purchase or shipment. |
| `order` | object |  | A Pay and Cancel card, sent alone; see the purchases skill |
| `order.merchant` | object | ✅ |  |
| `order.merchant.name` | string | ✅ |  |
| `order.merchant.url` | string | ✅ |  |
| `order.items` | object[] | ✅ |  |
| `order.items[].title` | string | ✅ |  |
| `order.items[].detail` | string |  |  |
| `order.items[].quantity` | integer |  |  |
| `order.items[].amount` | object | ✅ |  |
| `order.items[].amount.amount` | number | ✅ |  |
| `order.items[].amount.currency` | string | ✅ |  |
| `order.items[].imageUrl` | string |  |  |
| `order.items[].url` | string |  |  |
| `order.charges` | object[] | ✅ |  |
| `order.charges[].kind` | string (enum) | ✅ |  Values: `shipping`, `tax`, `fee`, `discount`. |
| `order.charges[].label` | string | ✅ |  |
| `order.charges[].detail` | string |  |  |
| `order.charges[].amount` | object | ✅ |  |
| `order.charges[].amount.amount` | number | ✅ |  |
| `order.charges[].amount.currency` | string | ✅ |  |
| `order.total` | object | ✅ |  |
| `order.total.amount` | number | ✅ |  |
| `order.total.currency` | string | ✅ |  |
| `order.shipTo` | string |  |  |
| `order.requiresShipping` | boolean |  |  |
| `order.payment` | object |  |  |
| `order.payment.method` | string (enum) | ✅ |  Values: `vault_card`, `x_money`, `stripe_link`, `shop_pay`. |
| `order.payment.card` | string |  |  |
| `order.paymentNote` | string |  |  |
| `order.promo` | object |  |  |
| `order.promo.outcome` | string (enum) | ✅ |  Values: `applied`, `none_worked`. |
| `order.promo.saved` | object |  |  |
| `order.promo.saved.amount` | number | ✅ |  |
| `order.promo.saved.currency` | string | ✅ |  |
| `order.promo.code` | string |  |  |
| `order.promo.note` | string |  |  |
| `order.priceHeldMinutes` | integer |  |  |
| `order.returnPolicy` | object |  |  |
| `order.returnPolicy.summary` | string | ✅ |  |
| `order.returnPolicy.url` | string |  |  |
| `order.gift` | object |  |  |
| `order.gift.recipientName` | string | ✅ |  |
| `order.gift.message` | string |  |  |
| `order.gift.giftReceipt` | boolean | ✅ |  |
| `order.gift.deliverBy` | string |  |  |
| `order.gift.arrivesBy` | string |  |  |
| `order.separatePayments` | boolean |  |  |
| `order.booking` | boolean |  | Set true only with cardHold on $0-due-now holds; omit on all paid or non-cardHold orders |
| `order.cardHold` | object |  | $0 hold for tickets, reservations, hotels, car rentals, appointments, classes, or events: booking true, requiresShipping false, vault_card; not for pre-orders that ship, free trials, or subscriptions |
| `order.cardHold.noShowFee` | object |  |  |
| `order.cardHold.noShowFee.amount` | number | ✅ |  |
| `order.cardHold.noShowFee.currency` | string | ✅ |  |
| `order.cardHold.cancellationPolicy` | string | ✅ |  |
| `purchase` | object |  | Result of a paid order card, after content |
| `purchase.order` | string | ✅ |  |
| `purchase.outcome` | string (enum) | ✅ |  Values: `placed`, `failed`, `unconfirmed`. |
| `purchase.orderNumber` | string |  |  |
| `purchase.reason` | string |  |  |
| `purchase.notPlaced` | string[] |  |  |
| `shipment` | object |  | Order shipping status, after one content sentence |
| `shipment.merchant` | object | ✅ |  |
| `shipment.merchant.name` | string | ✅ |  |
| `shipment.merchant.url` | string | ✅ |  |
| `shipment.merchant.logoUrl` | string |  |  |
| `shipment.orderNumber` | string | ✅ |  |
| `shipment.stage` | string (enum) | ✅ |  Values: `placed`, `in_transit`, `arriving_today`, `delivered`, `delayed`, `cancelled`. |
| `shipment.status` | string |  |  |
| `shipment.expectedDeliveryDate` | string |  | YYYY-MM-DD |
| `shipment.items` | object[] | ✅ |  |
| `shipment.items[].title` | string | ✅ |  |
| `shipment.items[].quantity` | integer |  |  |
| `shipment.items[].imageUrl` | string |  |  |
| `shipment.tracking` | object |  |  |
| `shipment.tracking.url` | string | ✅ |  |
| `shipment.tracking.carrier` | string |  |  |
| `reply_to` | string |  |  |
| `channel` | string |  |  |
| `end_turn` | boolean |  |  |

## SetOnePasswordPreference

Save whether the user wants 1Password offered. The setting is per user, not per device. Call it with declined true when the user says they don't use or don't want 1Password: logins then go to the in-chat form and the optional Connect 1Password card is no longer suggested. Call it with declined false only when they later say they want it offered again. It shows nothing to the user. An explicit ask to set up 1Password still goes to RequestOnePasswordConnect, and connecting 1Password clears the setting. When the user asks to disconnect, remove, or unlink 1Password, don't call this tool. Write e.g. "Open your [1Password settings](grokbot://app/v1/plugin/native?id=onepassword) and click Disconnect", and the desktop path: Connect apps (or Marketplace) at the bottom of the sidebar, then 1Password, then Disconnect; in Slack, give only the path. When 1Password is connected to another Grok Bot account the user can't open, or that Disconnect fails, they disconnect from the 1Password side instead: sign in at https://start.1password.com/integrations, find Grok Bot, click Disconnect, then connect again. Those are the only two links you may give for 1Password.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `declined` | boolean | ✅ | true when the user says they don't use or don't want 1Password; false when they later say they want it offered again. |

## UpdateCart

Change the user's shopping cart, the same cart they see and check out in the app. The app keeps this cart apart from any store website's cart, and it holds items from any store. When the user says "the cart" or "my cart", they mean this cart even when they name an item's store, so use this tool rather than a browser. Changing it never touches a store's site. Only when the user names a store's own cart or site, such as "my Amazon cart" or "the cart on target.com", change that store's cart instead. When it's unclear which cart they mean, ask before you change anything. add puts one item in with the details the store shows, and adds to its quantity when the same item is already there. set_quantity changes one line; quantity 0 removes it. remove takes lines out. clear empties the cart. end_checkout ends the cart's checkout in progress; use it only when the user asks to end the checkout or to change what's in it, never on your own, such as to clear a stuck task, and only after StopSubagent with all: true. It never buys anything: the user checks out from the cart. The result lists the cart as it now stands.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `add`, `set_quantity`, `remove`, `clear`, `end_checkout`. |
| `item` | object |  | For add: the item to put in the cart. |
| `item.title` | string | ✅ | The product name as the store shows it. |
| `item.offer_url` | string | ✅ | The store's product page URL for this exact item. |
| `item.store_name` | string | ✅ | The store or merchant selling it. |
| `item.image_url` | string |  |  |
| `item.price` | number | ✅ | The unit price the store shows, in currency units, such as 24.99. _(minimum=0)_ |
| `item.currency` | string |  | Uppercase ISO currency code, such as EUR. Defaults to USD. |
| `item.options` | object[] |  | The chosen variant, such as [{"name": "Size", "value": "M"}]. |
| `item.options[].name` | string | ✅ |  |
| `item.options[].value` | string | ✅ |  |
| `line_id` | string |  | For set_quantity: the line's id from ViewCart. |
| `line_ids` | string[] |  | For remove: the lines' ids from ViewCart. |
| `quantity` | integer |  | For add: how many to add, 1 to 99, default 1. For set_quantity: the new quantity, 0 to 99; 0 removes the line. |

## Vault

The user's vault holds saved contact info (addresses, phones, emails), cards, logins, and values the user typed into a Secure Form in this chat. Follow the `vault` skill.
An address, phone, or email the user gives for themselves or anyone they name goes here, not in memory, even when the user says remember. Call list before saving the user's own details, and update an existing entry when one matches.
When the user gives a name, address, phone, or email in chat, save it once the task is done, without asking first: fill a missing detail on the entry you used, update a saved detail only when they say it changed, else save a new entry; then say in one line what you saved. Skip it if they said not to keep it.
- list: everything above, with entry ids and the fill references of cards and logins; never a password.
- save takes kind "contact" with details the user gave you, or kind "card" for an empty card form. When the user sent card details in chat, call RequestUserForm per the `purchases` skill instead.
- save kind "login" creates a login for a sign-up where the user let you pick the password. The vault generates the password, and you never see it.
- update: a contact info id with only the fields that change, or kind, id, and details. A card also takes card_number and security_code.
- update kind "login" regenerates the password under page rules for a sign-up login an agent saved, only when the sign-up page rejected its password before the account exists. Never call it after sign-up succeeds, and ask the user when unsure. A login the user saved is refused because only the user changes its password.
- delete: a contact info id from list.
Contact changes apply at once, and the result says what changed. Login secrets change only in Settings › Vault, except through update kind "login" above.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ |  Values: `list`, `save`, `update`, `delete`, `use_on_page`. |
| `kind` | string (enum) |  | Only this kind on list. On save, "contact" by default, "card", or "login". On update, "login" for a new generated password. Values: `contact`, `card`, `login`. |
| `id` | string |  | Contact id from list for update or delete; with kind "login", a sign-up login an agent saved. Login id from list for use_on_page. _(minLength=1)_ |
| `title` | string |  | On list, only entries with this exact title, such as one the user quoted. _(minLength=1, maxLength=200)_ |
| `contact` | object |  | Details for save, or only changed fields for update. phones and emails hold every value, primary first. |
| `contact.label` | string |  | Who or what it is for, such as "Home", "Work", or "Mom". |
| `contact.name` | string |  |  |
| `contact.line1` | string |  |  |
| `contact.line2` | string |  |  |
| `contact.city` | string |  |  |
| `contact.region` | string |  |  |
| `contact.postal_code` | string |  |  |
| `contact.country` | string |  | Two-letter ISO code, such as "US". |
| `contact.phone` | string |  |  |
| `contact.email` | string |  |  |
| `contact.phones` | string[] |  |  |
| `contact.emails` | string[] |  |  |
| `details` | object |  |  |
| `login` | object |  | The new account for save with kind "login". |
| `login.site` | string | ✅ | The https sign-up page. _(minLength=1)_ |
| `login.username` | string | ✅ | The email or username the account signs up with. _(minLength=1)_ |
| `login.title` | string |  | Defaults to the site's host. _(minLength=1)_ |
| `password` | object |  | kind "login": sign-up password rules (defaults: length 12, all classes on). |
| `password.length` | integer |  |  _(minimum=8, maximum=64)_ |
| `password.lowercase` | boolean |  |  |
| `password.uppercase` | boolean |  |  |
| `password.digits` | boolean |  |  |
| `password.symbols` | boolean |  |  |

## ViewCart

Read the user's shopping cart, the same cart they see in the app: each item with its quantity, price, options and store, and the total. The app keeps this cart apart from any store website's cart, and it holds items from any store. When the user says "the cart" or "my cart", they mean this cart even when they name an item's store, so use this tool rather than a browser. Each line starts with its id, which UpdateCart takes.

_No arguments._
