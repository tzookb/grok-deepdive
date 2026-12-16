# `cursor.device` (cursor)

Built in: the user's phone and Mac: calendar, reminders, notes, home, health, alarms and location.

- DeviceGetLocation: Get the user's location from their phone or computer when the answer depends on where they are.
- IOSControlHome: Change the user's Apple Home accessories when they ask: lights, switches, fans, blinds, locks, garage doors, security systems, or thermostats.
- IOSManageAlarms: List or cancel iPhone alarms and timers Grok Bot set (action "list" first).
- IOSReadHealth: Read Apple Health if asked: vitals, glucose, activity, sleep, weight, diet, cycle, mood, medication.
- IOSReadHome: Read the user's Apple Home accessories and their state when they ask about their home.
- IOSReadReminders: Read the user's iPhone reminders when they ask about their to-dos, reminders, or what is due.
- IOSWriteReminders: Add, change, check off, or delete the user's iPhone reminders when they ask.
- MobileReadCalendar: Read the user's phone calendar when they ask about their schedule, agenda, free time, or a meeting.
- MobileReadContacts: Look up a person's phone number, email, or other details in the user's phone contacts when they ask.
- MobileSetAlarm: Set a phone alarm (kind "alarm" + time) or timer (kind "timer" + durationSeconds).
- MobileWriteCalendar: Add, move, rename, or delete events on the user's phone calendar when they ask.

**11 tools**

| Tool | Summary |
|---|---|
| [`DeviceGetLocation`](#devicegetlocation) | Get the user's current location from their phone or computer. |
| [`IOSControlHome`](#ioscontrolhome) | Control accessories in the user's Apple Home (HomeKit) on their iPhone: turn lights, switches, outlets, and fans on or off; set brightness, color, fan speed, o… |
| [`IOSManageAlarms`](#iosmanagealarms) | List or cancel the alarms and timers that MobileSetAlarm set on the user's iPhone. |
| [`IOSReadHealth`](#iosreadhealth) | Read the user's Apple Health data on their iPhone: heart rate, resting heart rate, HRV, steps and other activity, workouts, mindful minutes, sleep, cardio fitn… |
| [`IOSReadHome`](#iosreadhome) | Read the user's Apple Home (HomeKit) setup on their iPhone: homes, rooms, accessories, and each accessory's current state, such as whether a light is on, its b… |
| [`IOSReadReminders`](#iosreadreminders) | Read the reminders in the Reminders app on the user's iPhone. |
| [`IOSWriteReminders`](#ioswritereminders) | Add, change, or delete a reminder in the Reminders app on the user's iPhone. |
| [`MobileReadCalendar`](#mobilereadcalendar) | Read the events on the user's phone calendar. |
| [`MobileReadContacts`](#mobilereadcontacts) | Look up people by name in the Contacts app on the user's phone, or list every contact it can see. |
| [`MobileSetAlarm`](#mobilesetalarm) | Set an alarm or start a timer on the user's phone. |
| [`MobileWriteCalendar`](#mobilewritecalendar) | Add an event to the calendar on the user's phone, change one, or delete one. |

## DeviceGetLocation

Get the user's current location from their phone or computer. Use it whenever the answer depends on where the user is right now — for example "where am I?", "what's the weather here?", or "find coffee near me". The result is JSON with latitude and longitude in degrees, accuracyMeters (the radius the fix is good to), and timestamp, the ISO 8601 instant the device took the fix. When accuracyMeters is large (with Precise Location off it can be several kilometers, and a computer's Wi-Fi fix is often coarser than a phone's GPS), don't claim street-level precision. It returns coordinates only, not an address or place name. It needs an OS permission on the phone or computer; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone or computer. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one machine that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `machineId` | string |  | A phone's or computer's machineId from ListMachines; omit when one machine offers the tool. |

## IOSControlHome

Control accessories in the user's Apple Home (HomeKit) on their iPhone: turn lights, switches, outlets, and fans on or off; set brightness, color, fan speed, or the position of blinds, doors, and windows; lock or unlock; open or close a garage door; arm or disarm a security system; or set a thermostat. Call IOSReadHome first. Only the controls it lists can change; values are absolute. Change one accessory by name with control and value; names match exactly, apart from case and spacing. Change every match the same way with all: true and the room, accessory, service, or kind that pick them. Or pass changes, a list of ids from IOSReadHome, for any set you choose, such as lights whose names start with C, half of them at random, or some on and others off. A call that matches nothing or has a value out of range changes nothing and says why. One change returns its target and the value written; all and changes return results, one per service or change, with status changed, unreachable (nothing written), unconfirmed (it may have changed; call IOSReadHome before retrying), or failed with the error. Tell the user what changed and what didn't. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `home` | string |  | The home's name. Required when the phone has more than one home. _(minLength=1)_ |
| `room` | string |  | The accessory's room. Pass it when names repeat across rooms, or with all. _(minLength=1)_ |
| `accessory` | string |  | The accessory's name, unless all is true. _(minLength=1)_ |
| `service` | string |  | The service's name, when the accessory has more than one service with the control. _(minLength=1)_ |
| `kind` | string (enum) |  | With all and no accessory, change only services of this kind. Values: `light`, `switch`, `outlet`, `fan`, `thermostat`, `blinds`, `lock`, `garageDoor`, `door`, `window`, `securitySystem`. |
| `all` | boolean |  | True to change every match that has the control. |
| `control` | string (enum) |  | What to change, as the read result lists it under controls. Values: `power`, `active`, `brightness`, `hue`, `saturation`, `colorTemperature`, `targetTemperature`, `rotationSpeed`, `targetPosition`, `lockTargetState`, `targetDoorState`, `securitySystemTargetState`, `targetHeatingCoolingState`. |
| `value` | boolean \| number \| string |  | The new value: true or false for power and active, one of its values from the read result for a lock, door, security system, or thermostat mode, otherwise a number in its range (percent; hue in degrees, colorTemperature in mireds, targetTemperature in °C). |
| `changes` | object[] |  | Instead of the fields above, changes, each with its own control and value and each id once. _(minItems=1, maxItems=100)_ |
| `changes[].id` | string | ✅ | A service's id, or an accessory's id when only one of its services has the control. _(minLength=1)_ |
| `changes[].accessory` | string | ✅ | That accessory's name, which must match. _(minLength=1)_ |
| `changes[].room` | string |  | Its room, which must match. _(minLength=1)_ |
| `changes[].home` | string |  | Its home, as home above. _(minLength=1)_ |
| `changes[].kind` | string (enum) |  | Its service's kind, which must match; the approval card counts by it. Values: `light`, `switch`, `outlet`, `fan`, `thermostat`, `blinds`, `lock`, `garageDoor`, `door`, `window`, `securitySystem`. |
| `changes[].control` | string (enum) | ✅ | As control above. Values: `power`, `active`, `brightness`, `hue`, `saturation`, `colorTemperature`, `targetTemperature`, `rotationSpeed`, `targetPosition`, `lockTargetState`, `targetDoorState`, `securitySystemTargetState`, `targetHeatingCoolingState`. |
| `changes[].value` | boolean \| number \| string | ✅ | As value above. |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## IOSManageAlarms

List or cancel the alarms and timers that MobileSetAlarm set on the user's iPhone. Grok Bot itself holds them; they are not in the Clock app, and the user can also cancel a running timer with the X (Cancel) button on its Live Activity. Call it with action "list" first: it returns each one's id, kind, state (scheduled, countdown, paused, or alerting), label when it has one, time (an alarm's HH:MM) and ringsAt (the ISO 8601 instant it rings, when known), plus the phone's timeZone. List always returns alarms and timers together: when the user asks about only alarms or only timers, answer with just that kind. Cancel works on either kind, so to cancel all their timers, pass the ids of every timer from list. Cancel only what the user asked to cancel; when it is unclear which one, list them and ask. To cancel, pass action "cancel" with ids from list. The result lists cancelled and notFound; notFound means it already rang or was cancelled. It uses the Alarms permission that setting them asked for. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `action` | string (enum) | ✅ | list shows what is set; cancel stops what you name. Call "list" first. Values: `list`, `cancel`. |
| `ids` | string[] |  | For cancel: the ids from list to cancel. _(minItems=1, maxItems=20)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## IOSReadHealth

Read the user's Apple Health data on their iPhone: heart rate, resting heart rate, HRV, steps and other activity, workouts, mindful minutes, sleep, cardio fitness (VO2 max), weight, blood oxygen, respiratory rate, blood pressure, blood glucose, nutrition, cycle tracking, state of mind, and medications. Use it only when the user asks about their own Health data or asks you to check it. Ask only for the metrics the question needs; for a broad question about their health, ask only for heart rate, resting heart rate, heart rate variability (HRV), steps, sleep, active energy, exercise minutes, and walking and running distance, and ask for workouts, mindful minutes, weight, blood oxygen, respiratory rate, or cardio fitness only when the user asks about them. Never ask for blood pressure, blood glucose, nutrition (dietary_energy, protein, carbohydrates, fat, fiber, sugar, sodium, water, caffeine), cycle tracking (menstrual_flow, intermenstrual_bleeding, ovulation_test_result), state of mind, the moods and emotions they logged (state_of_mind), or medications, on a broad question or any other, unless the user names it, and ask only for the nutrients or the kind of cycle data the user names. When the user asks about their nutrition or diet without naming a nutrient, ask only for dietary_energy, protein, carbohydrates, and fat. A workout's average heart rate comes back only when the same call also asks for heart_rate, so add heart_rate to a workouts call only when the question is about heart rate during workouts. It only reads. Its results are only for answering the user: don't save them to memory or pass them to another tool or person unless the user asks, and don't diagnose a condition. Days are calendar days in the phone's time zone, and sleep counts for the day it ended, so last night's sleep is today's. The result is JSON: from and to (the days actually read), the phone's IANA timeZone, and one list per metric asked for; when one applies, a note beside it says how to read what came back and what to tell the user about data that is missing. Present times in the user's local time, and distance and weight in the units the user uses. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `metrics` | string (enum)[] | ✅ | Which Health data to read. _(minItems=1)_ |
| `from` | string |  | First day to read, as a plain date in the phone's time zone (2026-10-20). Defaults to 6 days before to. |
| `to` | string |  | Last day to read, inclusive. Defaults to today on the phone. The phone reads at most the 31 days that end on to. |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## IOSReadHome

Read the user's Apple Home (HomeKit) setup on their iPhone: homes, rooms, accessories, and each accessory's current state, such as whether a light is on, its brightness, a thermostat's temperature, whether a lock is locked, whether a garage door is open, or whether a security system is armed. Use it whenever the user asks about their home, lights, thermostat, locks, garage doors, security system, or sensors, and before IOSControlHome to get an accessory's exact name and id. It only reads; use IOSControlHome to change something. The result is JSON: homes with name, primary (true for the user's main home in Apple Home), rooms, and accessories (id, name, room, category when Apple Home files it as a door, lock, garage door opener, window, or security system, reachable, and services with id, kind, name, state, and the controls IOSControlHome accepts, each with its range or values), and truncated. Ids are stable, so IOSControlHome changes can name exactly the services you pick. The primary home comes first. When truncated is true, accessories past a size limit were left out, though every home and room is still listed; pass home to read one home, and tell the user if what they asked about may be among those left out. Temperatures are in °C. An accessory that is not reachable may show an old state, and a service's stale lists the state keys its accessory did not answer for just now, which may be old too. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `home` | string |  | Read only the home with this name. Omit to read every home. _(minLength=1)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## IOSReadReminders

Read the reminders in the Reminders app on the user's iPhone. Use it whenever the user asks what is on their to-do list, what reminders they have, what is due, or whether they already have a reminder for something. It only reads; use IOSWriteReminders to add, change, or delete a reminder. The result is JSON: the phone's IANA timeZone, the Reminders lists (id, title, allowsModifications), and reminders with id, title, listId, completed, and optional list (the list's title), due, alertAt (when the phone notifies the user), repeat, completedAt, and notes. due is a plain date (2026-10-10) when the reminder has no time or is due at exactly midnight, or an ISO 8601 instant otherwise. truncated is true when limit cut the list. Present times in the user's local time. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `status` | string (enum) |  | Which reminders to read: not done yet, done, or both. Defaults to incomplete. Values: `incomplete`, `completed`, `all`. |
| `listId` | string |  | Read only this Reminders list, by an id from an earlier result. Omit for every list. _(minLength=1)_ |
| `limit` | integer |  | Most reminders to return: not done first, soonest due; then done, most recently completed. Defaults to 100. _(minimum=1, maximum=500)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## IOSWriteReminders

Add, change, or delete a reminder in the Reminders app on the user's iPhone. Without id it adds one. With id and currentTitle from IOSReadReminders it changes only the fields you pass, or, with delete: true and nothing else, deletes it. Delete only when the user asks to delete or remove it; a finished reminder is completed: true. When the list or currentTitle you pass matches nothing, the call saves nothing and returns the near matches: confirm with the user and retry with the exact name. The result is JSON: action (created, updated, deleted, or alreadyGone) and, except for alreadyGone, the reminder as IOSReadReminders returns it. alreadyGone means no reminder has that id, so nothing was deleted: read the reminders again before telling the user, and don't retry that id. Otherwise tell the user the list and title from the result. When the user asks to be reminded of something themselves, at a time, in a few minutes, on a date, or on a repeat, save it here, not as a routine: a reminder with a time alerts them then even while you are not running. Use a routine when you must do work at that time or the reminder is for someone else or a group chat. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string |  | A reminder id from IOSReadReminders to change or delete that reminder. Omit to add a new one. _(minLength=1)_ |
| `currentTitle` | string |  | Required with id: that reminder's title exactly as IOSReadReminders returned it, which is "" for a reminder with no title. The phone refuses the change or delete if the reminder has a different title. |
| `delete` | boolean |  | true deletes the reminder with this id. Pass it only with id and currentTitle, and only when the user asks to delete or remove that reminder. |
| `title` | string |  | The reminder's text. Required for a new reminder. _(minLength=1)_ |
| `notes` | string \| null |  | Notes on the reminder. null removes them. |
| `due` | string \| null |  | When it is due. A plain date (2026-10-10) is due that day with no time; a date-time with no offset is that time on the phone. null removes the due date. |
| `completed` | boolean |  | true marks it done, false marks it not done. |
| `list` | string |  | For a new reminder, the title of the Reminders list to add it to, as IOSReadReminders lists it. Pass it only when the user names that list in the chat; otherwise omit it and the reminder goes in the phone's default list. _(minLength=1)_ |
| `repeat` | object \| null |  | Makes the reminder repeat from its due date, so it needs one. null stops it repeating. |
| `location` | object \| null |  | Alerts on arriving at (enter) or leaving (leave) the place named title: here is latitude and longitude from DeviceGetLocation, elsewhere an address; ask the user for an address you don't know, such as home. null removes it. |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## MobileReadCalendar

Read the events on the user's phone calendar. Use it whenever the user asks what is on their calendar, schedule, or agenda, whether they are free or busy, or about a specific meeting — for example "what's on my calendar tomorrow?" means from = to = tomorrow's date as a plain date (a plain date runs through the end of that day on the phone). It only reads; it never creates, changes, or deletes events. The result is JSON: the window actually read, the phone's IANA timeZone, and events with ISO 8601 start and end instants, allDay, and optional location and calendar name. readOnly: true marks an event in a calendar that doesn't allow changes, and repeats: true marks an event in a repeating series; neither can be changed or deleted with MobileWriteCalendar. truncated is true when limit cut the list. Present times in the user's local time. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `from` | string |  | ISO 8601 start of the window. A date with no time (2026-09-20) is that day's midnight on the phone. Defaults to now. |
| `to` | string |  | ISO 8601 end of the window. A date with no time is inclusive: it runs through the end of that day on the phone, so from and to can be the same date for one whole day. Defaults to 7 days after from; the phone clamps the window to 31 days. |
| `limit` | integer |  | Most events to return, earliest first. Defaults to 100. _(minimum=1, maximum=500)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## MobileReadContacts

Look up people by name in the Contacts app on the user's phone, or list every contact it can see. Use it whenever the user asks for someone's phone number, email, address, or birthday, or names a person whose details you need. It only reads. Omit query only when the user asks to see or go through their contacts. With a query, results are ranked fuzzy matches: every contact's names are scored against the query, ignoring case, accents, punctuation, and titles like Dr. or Ms., so a first name, a last name, the start of a name (Luke finds Luke Skywalker), or a near spelling (Jon finds John) all work. The result is JSON: contacts, most similar first, each with id, name, match ("exact" when the whole name is the query, "partial" when every word of the query starts one of the contact's names, "close" when the name is only spelled like the query, so confirm a close match with the user before acting on it), phones (label, and the number as the user stored it, not E.164: convert it to E.164, such as +14155550100, before passing it to SendIMessage or any other tool that takes E.164), emails (label and address), and when set givenName, middleName, familyName, nickname, company, jobTitle, department, addresses (label and one-line text), and birthday (YYYY-MM-DD, or --MM-DD with no year). truncated is true when limit cut the list. Without a query, the result lists contacts by name, 50 a page unless limit says otherwise, as contacts (id, name, and phone (label and the first stored number, not E.164, like phones) when set), total, and nextOffset when more remain. Pass nextOffset as offset only when the user wants the next page. Either way, limitedAccess is true when the user shared only some contacts with Grok Bot, so a missing person may still be in their Contacts. When limitedAccess is true, the person is not in the result, and the user expects them in their Contacts, run the same call again with requestMoreAccess true: the user also gets a card in the chat to give Grok Bot full access. Set it only then. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string |  | The name to look up: a first, last, or full name, a nickname, or a company. Use the name the user said, even if it may be misspelled. Omit to list contacts. _(minLength=1, maxLength=100)_ |
| `limit` | integer |  | Most contacts to return. Defaults to 10 for a query, or 50 when listing. _(minimum=1, maximum=50)_ |
| `offset` | integer |  | Only when listing: the nextOffset of the previous page. _(minimum=0)_ |
| `requestMoreAccess` | boolean |  | With a query, only after an earlier call returned limitedAccess true without the person the user expects: also post a card that lets the user give Grok Bot full access to their Contacts. |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## MobileSetAlarm

Set an alarm or start a timer on the user's phone. Use it when the user asks to be woken or alerted at a clock time (kind "alarm" with time) or to count down a length of time, such as "set a timer for 10 minutes" (kind "timer" with durationSeconds). An alarm rings once; it cannot repeat. An alarm takes only a clock time and rings the next time the phone's clock shows it, so it always rings within the next 24 hours and cannot be set more than 24 hours ahead. When the user asks for a time more than 24 hours away, such as 18:00 tomorrow asked before 18:00 today, don't call it: tell them it can only ring at the next 18:00, which is today, and ask whether they want that. The tool only creates, and nothing can change one: to change it, cancel it and set another. To list or cancel them, use IOSManageAlarms when it is among your tools. When it is not, you cannot see or cancel them on that phone, so when the user asks to see or cancel an alarm or timer, tell them how to do it themselves: on Android, open the Clock app and dismiss the alarm or stop the timer there; on an iPhone, let it ring and dismiss it. The result is JSON with the phone's IANA timeZone and ringsAt, the ISO 8601 instant it will ring. Tell the user when it will ring in their local time. When the result has no handedOffToClockApp, the phone is an iPhone and Grok Bot holds the alarm or timer itself, so it does not show in the Clock app: tell the user that, and, when IOSManageAlarms is among your tools, that they can ask you to see or cancel it. If ringsAt's local time is not the time you asked for, that time does not exist on that day because the clocks spring forward: tell the user it will ring around the clock change rather than giving ringsAt as exact. When the result has handedOffToClockApp true, the phone passed the request to its Clock app, which does not confirm it saved it: say it was sent to the Clock app and ask the user to check there, rather than saying it is set. On an iPhone it needs the Alarms permission; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. Android needs no permission. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `kind` | string (enum) | ✅ | alarm rings at a clock time; timer counts down a duration. Values: `alarm`, `timer`. |
| `time` | string |  | For an alarm: the phone's local clock time in 24-hour HH:MM. It rings once, the next time the phone's clock shows it, so always within 24 hours. _(pattern=^([01]\d\|2[0-3]):([0-5]\d)$)_ |
| `durationSeconds` | integer |  | For a timer: how long it counts down, in seconds. _(minimum=1, maximum=86400)_ |
| `label` | string |  | A short name shown when it rings, such as "Pasta" or "Gym". _(minLength=1, maxLength=60)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |

## MobileWriteCalendar

Add an event to the calendar on the user's phone, change one, or delete one. Use it when the user asks to schedule, book, or put something on their calendar, to rename, move, or reschedule an event, or to delete, remove, or cancel one. Without id it adds a new event and needs title and start. With an id, currentTitle, and currentStart from MobileReadCalendar it changes only the fields you pass, or, with delete: true and nothing else, deletes that event; the phone refuses when the event behind id has a different title or start. A new event goes in the phone's default calendar; pass calendar only when the user names another calendar. Calendar names and currentTitle match regardless of case, spacing, punctuation, accents, and emoji, but nothing looser: when no single calendar or event has that name, the call changes nothing and returns the candidate names, including near-misses, so confirm with the user and retry with the exact name. It can't change or delete an event MobileReadCalendar marks readOnly or repeats, so don't call it for one: tell the user to change it in their Calendar app instead. It never invites anyone. The result is JSON: action (created, updated, deleted, or alreadyGone) and, except for alreadyGone, the event as MobileReadCalendar returns it. alreadyGone means no event on the phone has that id any more, and none with that title starts at currentStart, so there is nothing to delete; tell the user it was already gone, and don't retry. If the id is gone but an event with that title still starts then, the phone refuses and names that event's id. For the other actions, tell the user the calendar, title, and time from the result, in their local time. It needs an OS permission on the phone; without it, the call posts a permission card in the chat and waits up to five minutes for the user to grant it, then runs. It runs on the user's phone. When the user's team asks before local tools run, each call first posts an approval card in the chat and runs only if the user allows it. Pass machineId only when ListMachines lists more than one phone that offers this tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `id` | string |  | An event id from MobileReadCalendar to change or delete that event. Omit to add a new one. _(minLength=1)_ |
| `currentTitle` | string |  | Required with id: that event's title as MobileReadCalendar returned it, which is "" for an untitled event. Case, spacing, punctuation, accents, and emoji don't matter; the phone refuses the change or delete if the title differs in any other way. |
| `currentStart` | string |  | Required with id: that event's start as MobileReadCalendar returned it. For an event with allDay true, pass just its date (2026-10-10), never a midnight date-time; the phone refuses a date-time for an all-day event. The phone also refuses the change or delete if the event starts at a different time. |
| `delete` | boolean |  | true deletes the event with this id. Pass it only with id, currentTitle, and currentStart, and only when the user asks to delete, remove, or cancel that event. |
| `title` | string |  | The event's title. Required for a new event. _(minLength=1)_ |
| `start` | string |  | When it starts. Required for a new event. A plain date (2026-10-10) makes it an all-day event; a date-time with no offset is that time on the phone. To change an event, start alone moves it and keeps its length. |
| `end` | string |  | When it ends, in the same form as start. For an all-day event, the plain date of its last day. Defaults to one hour after start, or the same day for an all-day event. Pass start and end together to switch an event between all-day and timed. |
| `location` | string \| null |  | Where it is. null removes it. |
| `notes` | string \| null |  | Notes on the event. null removes them. |
| `calendar` | string |  | For a new event, the name of the calendar to add it to, as MobileReadCalendar names it. Pass it only when the user names that calendar in the chat; otherwise omit it and the event goes in the phone's default calendar. _(minLength=1)_ |
| `machineId` | string |  | A phone's machineId from ListMachines; omit when one phone offers the tool. |
