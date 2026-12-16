# `user-Google-calendar` (mcp)

**15 tools**

| Tool | Summary |
|---|---|
| [`check_availability`](#check_availability) | Look up busy blocks for up to 25 people or calendars over a time range (the free/busy lookup): each calendar's busy intervals come back under its email, so fre… |
| [`create_event`](#create_event) | Create an event: timed (RFC 3339 startTime/endTime) or all-day (YYYY-MM-DD dates with allDay; endTime is exclusive, the day AFTER the last day). |
| [`create_events`](#create_events) | Create several events at once; each item takes create_event's arguments. |
| [`delete_event`](#delete_event) | Delete an event from a calendar (for the user's own copy of an invitation, this declines and removes it). |
| [`delete_events`](#delete_events) | Delete several events at once; each item takes delete_event's arguments. |
| [`get_event`](#get_event) | Get one event in full: title, complete description, times, location, organizer, every attendee with their RSVP, recurrence rules, and conference entry points (… |
| [`list_calendars`](#list_calendars) | List the calendars on the user's calendar list: each one's id (the value other tools take as calendarId), name, description, time zone, access role, and whethe… |
| [`list_event_instances`](#list_event_instances) | List one recurring event's occurrences in a time range, by the series id (a recurring event's id, or an instance's recurringEventId): each one's id, status, an… |
| [`list_events`](#list_events) | List one calendar's events in start order, expanded so each occurrence of a recurring event appears once (recurringEventId ties them back together). |
| [`respond_to_event`](#respond_to_event) | RSVP to an event the user is invited to: accepted, declined, or tentative, with an optional note for the organizer. |
| [`respond_to_events`](#respond_to_events) | RSVP to several events at once; each item takes respond_to_event's arguments. |
| [`search_events`](#search_events) | Keyword-search the user's primary calendar: matches title, description, location, and attendee names/emails (all terms must match). |
| [`suggest_time`](#suggest_time) | Find periods when everyone listed is free (from their free/busy), within the search window and the optional preferences, earliest first. |
| [`update_event`](#update_event) | Update an event; only the provided fields change. |
| [`update_events`](#update_events) | Update several events at once; each item takes update_event's arguments except attachments (use update_event for those). |

## check_availability

Look up busy blocks for up to 25 people or calendars over a time range (the free/busy lookup): each calendar's busy intervals come back under its email, so free time is the gaps between them; calendars the user cannot see land under `errors` instead of appearing empty-free. Feed it attendee emails before proposing a meeting time. Returns raw Calendar JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `emails` | string[] |  | The people or calendars to check, by email (the user's own address works too). _(minItems=1, maxItems=25)_ |
| `startTime` | string | ✅ | Range start, RFC 3339, e.g. 2026-09-21T09:00:00-04:00. |
| `endTime` | string | ✅ | Range end, RFC 3339. |
| `timeZone` | string |  | IANA time zone the busy intervals are rendered in (default UTC). _(minLength=1)_ |

## create_event

Create an event: timed (RFC 3339 startTime/endTime) or all-day (YYYY-MM-DD dates with allDay; endTime is exclusive, the day AFTER the last day). Attendees are invited by email; sendUpdates controls whether they are emailed. googleMeet attaches a Meet link (returned under conferenceData). recurrence makes it repeat. Returns the created event with its id and htmlLink.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `summary` | string | ✅ | Event title. _(minLength=1)_ |
| `startTime` | string | ✅ | Start: RFC 3339 timestamp (2026-09-20T15:00:00-04:00), or YYYY-MM-DD with allDay. |
| `endTime` | string | ✅ | End: RFC 3339 timestamp, or the exclusive YYYY-MM-DD end date with allDay. |
| `allDay` | boolean |  | true: an all-day event; startTime/endTime are dates. |
| `timeZone` | string |  | IANA time zone for startTime/endTime without an offset, and the zone a recurring series repeats in. _(minLength=1)_ |
| `description` | string |  | Event description. |
| `location` | string |  | Free-form location. |
| `attendees` | object[] |  | Guests to invite (max 100): each an email, or {email, displayName, optional, resource, additionalGuests}. _(minItems=1, maxItems=100)_ |
| `attendees[].email` | string | ✅ |  _(pattern=^(?:[A-Za-z0-9_'+\-]+\.)*[A-Za-z0-9_'+\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\-]*\.)+[A-Za-z]{2,}$, format=email)_ |
| `attendees[].displayName` | string |  | Name shown for the guest. |
| `attendees[].optional` | boolean |  | true: an optional guest. |
| `attendees[].resource` | boolean |  | true: a resource such as a room. Only takes effect when first invited. |
| `attendees[].additionalGuests` | integer |  | Extra guests they bring. _(minimum=0)_ |
| `recurrence` | string[] |  | RFC 5545 recurrence lines, e.g. ["RRULE:FREQ=WEEKLY;BYDAY=MO,WE"]. Requires timeZone, the zone the series expands in. Omit for a one-off event. _(minItems=1, maxItems=10)_ |
| `googleMeet` | boolean |  | true: attach a Google Meet link. |
| `sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |
| `eventType` | string (enum) |  | The event's kind (default: a regular event). Values: `default`, `outOfOffice`, `focusTime`, `workingLocation`, `birthday`. |
| `workingLocationProperties` | object |  | Where the user works, for a workingLocation event (default homeOffice). |
| `workingLocationProperties.type` | string (enum) |  |  Values: `homeOffice`, `customLocation`, `officeLocation`. |
| `workingLocationProperties.customLocationLabel` | string |  | Required for customLocation. _(minLength=1)_ |
| `workingLocationProperties.officeLocation` | object |  | For officeLocation. |
| `workingLocationProperties.officeLocation.buildingId` | string |  |  |
| `workingLocationProperties.officeLocation.floorId` | string |  |  |
| `workingLocationProperties.officeLocation.floorSectionId` | string |  |  |
| `workingLocationProperties.officeLocation.deskId` | string |  |  |
| `workingLocationProperties.officeLocation.label` | string |  |  |
| `attachments` | object[] |  | Google Drive files to attach. _(minItems=1, maxItems=25)_ |
| `attachments[].fileUrl` | string | ✅ | The file's Google Drive URL. _(format=uri)_ |
| `attachments[].title` | string |  | Attachment title. |
| `visibility` | string (enum) |  | Who sees the event's details: the calendar's default, public, or private (attendees only). Values: `default`, `public`, `private`, `confidential`. |
| `colorId` | string |  | Event color id, "1" to "11". _(pattern=^\d{1,2}$)_ |
| `availability` | string (enum) |  | busy blocks the time on the calendar; free leaves it open. Values: `busy`, `free`. |
| `reminders` | object[] |  | Reminders replacing the calendar's defaults for this event. _(maxItems=5)_ |
| `reminders[].method` | string (enum) | ✅ |  Values: `email`, `popup`. |
| `reminders[].minutes` | integer | ✅ |  _(minimum=0, maximum=40320)_ |
| `useDefaultReminders` | boolean |  | true: the calendar's default reminders. false without reminders: none. |
| `guestPermissions` | object |  | What guests other than the organizer may do. |
| `guestPermissions.guestsCanInviteOthers` | boolean |  |  |
| `guestPermissions.guestsCanModify` | boolean |  |  |
| `guestPermissions.guestsCanSeeGuests` | boolean |  |  |
| `googleMeetUrl` | string |  | An existing Google Meet link or meeting code (abc-defg-hij) to attach. Wins over googleMeet. _(minLength=1)_ |

## create_events

Create several events at once; each item takes create_event's arguments. Up to 50 items per call, sent as one Calendar batch. Returns succeeded and failed counts and one result per item, in order, with its index, ok, status, and the event or the error; a failed item does not stop the others.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `items` | object[] | ✅ | The events to create, each with create_event's arguments. _(minItems=1, maxItems=50)_ |
| `items[].calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `items[].summary` | string | ✅ | Event title. _(minLength=1)_ |
| `items[].startTime` | string | ✅ | Start: RFC 3339 timestamp (2026-09-20T15:00:00-04:00), or YYYY-MM-DD with allDay. |
| `items[].endTime` | string | ✅ | End: RFC 3339 timestamp, or the exclusive YYYY-MM-DD end date with allDay. |
| `items[].allDay` | boolean |  | true: an all-day event; startTime/endTime are dates. |
| `items[].timeZone` | string |  | IANA time zone for startTime/endTime without an offset, and the zone a recurring series repeats in. _(minLength=1)_ |
| `items[].description` | string |  | Event description. |
| `items[].location` | string |  | Free-form location. |
| `items[].attendees` | object[] |  | Guests to invite (max 100): each an email, or {email, displayName, optional, resource, additionalGuests}. _(minItems=1, maxItems=100)_ |
| `items[].attendees[].email` | string | ✅ |  _(pattern=^(?:[A-Za-z0-9_'+\-]+\.)*[A-Za-z0-9_'+\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\-]*\.)+[A-Za-z]{2,}$, format=email)_ |
| `items[].attendees[].displayName` | string |  | Name shown for the guest. |
| `items[].attendees[].optional` | boolean |  | true: an optional guest. |
| `items[].attendees[].resource` | boolean |  | true: a resource such as a room. Only takes effect when first invited. |
| `items[].attendees[].additionalGuests` | integer |  | Extra guests they bring. _(minimum=0)_ |
| `items[].recurrence` | string[] |  | RFC 5545 recurrence lines, e.g. ["RRULE:FREQ=WEEKLY;BYDAY=MO,WE"]. Requires timeZone, the zone the series expands in. Omit for a one-off event. _(minItems=1, maxItems=10)_ |
| `items[].googleMeet` | boolean |  | true: attach a Google Meet link. |
| `items[].sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |
| `items[].eventType` | string (enum) |  | The event's kind (default: a regular event). Values: `default`, `outOfOffice`, `focusTime`, `workingLocation`, `birthday`. |
| `items[].workingLocationProperties` | object |  | Where the user works, for a workingLocation event (default homeOffice). |
| `items[].workingLocationProperties.type` | string (enum) |  |  Values: `homeOffice`, `customLocation`, `officeLocation`. |
| `items[].workingLocationProperties.customLocationLabel` | string |  | Required for customLocation. _(minLength=1)_ |
| `items[].workingLocationProperties.officeLocation` | object |  | For officeLocation. |
| `items[].workingLocationProperties.officeLocation.buildingId` | string |  |  |
| `items[].workingLocationProperties.officeLocation.floorId` | string |  |  |
| `items[].workingLocationProperties.officeLocation.floorSectionId` | string |  |  |
| `items[].workingLocationProperties.officeLocation.deskId` | string |  |  |
| `items[].workingLocationProperties.officeLocation.label` | string |  |  |
| `items[].attachments` | object[] |  | Google Drive files to attach. _(minItems=1, maxItems=25)_ |
| `items[].attachments[].fileUrl` | string | ✅ | The file's Google Drive URL. _(format=uri)_ |
| `items[].attachments[].title` | string |  | Attachment title. |
| `items[].visibility` | string (enum) |  | Who sees the event's details: the calendar's default, public, or private (attendees only). Values: `default`, `public`, `private`, `confidential`. |
| `items[].colorId` | string |  | Event color id, "1" to "11". _(pattern=^\d{1,2}$)_ |
| `items[].availability` | string (enum) |  | busy blocks the time on the calendar; free leaves it open. Values: `busy`, `free`. |
| `items[].reminders` | object[] |  | Reminders replacing the calendar's defaults for this event. _(maxItems=5)_ |
| `items[].reminders[].method` | string (enum) | ✅ |  Values: `email`, `popup`. |
| `items[].reminders[].minutes` | integer | ✅ |  _(minimum=0, maximum=40320)_ |
| `items[].useDefaultReminders` | boolean |  | true: the calendar's default reminders. false without reminders: none. |
| `items[].guestPermissions` | object |  | What guests other than the organizer may do. |
| `items[].guestPermissions.guestsCanInviteOthers` | boolean |  |  |
| `items[].guestPermissions.guestsCanModify` | boolean |  |  |
| `items[].guestPermissions.guestsCanSeeGuests` | boolean |  |  |
| `items[].googleMeetUrl` | string |  | An existing Google Meet link or meeting code (abc-defg-hij) to attach. Wins over googleMeet. _(minLength=1)_ |

## delete_event

Delete an event from a calendar (for the user's own copy of an invitation, this declines and removes it). Immediate and not undoable through this tool. Returns a confirmation.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |
| `scope` | string (enum) |  | For a repeating event. thisAndFollowing deletes the named occurrence and every later one by ending the series just before it; earlier occurrences stay as they are. Name that occurrence by its id from list_event_instances as eventId, or by the series id with followingFrom. this and all (the default) act on eventId as given. Values: `this`, `thisAndFollowing`, `all`. |
| `followingFrom` | string |  | With thisAndFollowing and the series id: the start of the first occurrence to change, an RFC 3339 time, or its YYYY-MM-DD date in an all-day series. _(minLength=1)_ |

## delete_events

Delete several events at once; each item takes delete_event's arguments. Immediate and not undoable through this tool. Up to 50 items per call, sent as one Calendar batch. Returns succeeded and failed counts and one result per item, in order, with its index, ok, status, and the event or the error; a failed item does not stop the others.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `items` | object[] | ✅ | The events to delete. _(minItems=1, maxItems=50)_ |
| `items[].calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `items[].eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `items[].sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |

## get_event

Get one event in full: title, complete description, times, location, organizer, every attendee with their RSVP, recurrence rules, and conference entry points (Google Meet link). Returns raw Calendar JSON.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |

## list_calendars

List the calendars on the user's calendar list: each one's id (the value other tools take as calendarId), name, description, time zone, access role, and whether it is the primary calendar. Returns raw Calendar JSON; pass nextPageToken back as pageToken for more.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `maxResults` | integer |  | Calendars per page (default 100, max 250). _(minimum=1, maximum=250)_ |
| `pageToken` | string |  | Pagination token from a previous nextPageToken. _(minLength=1)_ |

## list_event_instances

List one recurring event's occurrences in a time range, by the series id (a recurring event's id, or an instance's recurringEventId): each one's id, status, and start and end at its current time. Cancelled occurrences are left out. Returns raw Calendar JSON; pass nextPageToken back as pageToken for more.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `startTime` | string |  | Only occurrences ending at or after this RFC 3339 timestamp. |
| `endTime` | string |  | Only occurrences starting before this RFC 3339 timestamp. |
| `maxResults` | integer |  | Occurrences per page (default 10, max 2500). _(minimum=1, maximum=2500)_ |
| `pageToken` | string |  | Pagination token from a previous nextPageToken. _(minLength=1)_ |

## list_events

List one calendar's events in start order, expanded so each occurrence of a recurring event appears once (recurringEventId ties them back together). Bound the read with startTime/endTime, and pass `query` to keyword-search title, description, location, and attendee names on this calendar. Each event's description is capped; descriptionTruncated marks the cut, and get_event returns it in full. Returns the calendar's summary and timeZone, the events, and nextPageToken when more match; pass it back as pageToken to continue.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `startTime` | string |  | Only events ending at or after this RFC 3339 timestamp, e.g. 2026-09-20T00:00:00Z. |
| `endTime` | string |  | Only events starting before this RFC 3339 timestamp. |
| `query` | string |  | Keyword search over this calendar's events: matches title, description, location, and attendee names/emails (all terms must match). _(minLength=1)_ |
| `maxResults` | integer |  | Events per page (default 100, max 250). _(minimum=1, maximum=250)_ |
| `pageToken` | string |  | Pagination token from a previous nextPageToken. _(minLength=1)_ |
| `timeZone` | string |  | IANA time zone the response's times are rendered in (default: the calendar's own). _(minLength=1)_ |
| `eventTypes` | string (enum)[] |  | Only events of these kinds (default: every kind but workingLocation and birthday). _(minItems=1)_ |
| `orderBy` | string (enum) |  | startTime (default); startTimeDesc, latest first, which needs startTime and endTime and answers one page; or lastModified: least recently changed first. Values: `startTime`, `startTimeDesc`, `lastModified`. |

## respond_to_event

RSVP to an event the user is invited to: accepted, declined, or tentative, with an optional note for the organizer. Fails when the user is not on the attendee list (their own solo events have no list to respond on). Returns the updated event.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `response` | string (enum) | ✅ | The RSVP. Values: `accepted`, `declined`, `tentative`. |
| `comment` | string |  | Optional response note shown to the organizer. |
| `sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |

## respond_to_events

RSVP to several events at once; each item takes respond_to_event's arguments. Up to 50 items per call, sent as one Calendar batch. Returns succeeded and failed counts and one result per item, in order, with its index, ok, status, and the event or the error; a failed item does not stop the others.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `items` | object[] | ✅ | The RSVPs, one per event. _(minItems=1, maxItems=50)_ |
| `items[].calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `items[].eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `items[].response` | string (enum) | ✅ | The RSVP. Values: `accepted`, `declined`, `tentative`. |
| `items[].comment` | string |  | Optional response note shown to the organizer. |
| `items[].sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |

## search_events

Keyword-search the user's primary calendar: matches title, description, location, and attendee names/emails (all terms must match). With startTime or endTime, every occurrence in that range is listed in start order; without a range, each recurring series appears once with its recurrence rules (list_event_instances lists its occurrences). For another calendar, use list_events with query. Returns the events and nextPageToken when more match; pass it back as pageToken to continue.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `query` | string | ✅ | The terms to search for (case-insensitive). _(minLength=1)_ |
| `startTime` | string |  | Only events ending at or after this RFC 3339 timestamp, e.g. 2026-09-20T00:00:00Z. |
| `endTime` | string |  | Only events starting before this RFC 3339 timestamp. |
| `maxResults` | integer |  | Events per page (default 50, max 250). _(minimum=1, maximum=250)_ |
| `pageToken` | string |  | Pagination token from a previous nextPageToken. _(minLength=1)_ |

## suggest_time

Find periods when everyone listed is free (from their free/busy), within the search window and the optional preferences, earliest first. Each slot is at least durationMinutes long. Calendars the user cannot see land under `errors` and do not count as free. Returns the slots in timeZone, and moreSlots when more fit than were returned.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `attendeeEmails` | string[] | ✅ | The people or calendars to find shared free time for, by email. _(minItems=1, maxItems=50)_ |
| `startTime` | string | ✅ | Search window start, RFC 3339 with an offset, e.g. 2026-09-21T09:00:00-04:00. |
| `endTime` | string | ✅ | Search window end, RFC 3339 with an offset. |
| `durationMinutes` | integer |  | Shortest free period worth returning, in minutes (default 30). _(minimum=1)_ |
| `timeZone` | string |  | IANA time zone for the preferences' hours and weekends and for the returned times (default: startTime's offset). _(minLength=1)_ |
| `preferences` | object |  | Limits on which free periods count. |
| `preferences.startHour` | string |  | Earliest local time of day, "HH:mm". _(pattern=^(?:[01]\d\|2[0-3]):[0-5]\d$\|^24:00$)_ |
| `preferences.endHour` | string |  | Latest local time of day, "HH:mm". _(pattern=^(?:[01]\d\|2[0-3]):[0-5]\d$\|^24:00$)_ |
| `preferences.excludeWeekends` | boolean |  | true: skip Saturdays and Sundays. |
| `preferences.pageSize` | integer |  | Most periods to return (default 5). _(minimum=1, maximum=50)_ |

## update_event

Update an event; only the provided fields change. startTime and endTime must be given together (with allDay when switching a timed event to all-day or back). addAttendees invites more people and removeAttendees uninvites by email; the rest of the guest list is preserved exactly, and everyone's RSVP state survives the update. Returns the updated event.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `summary` | string |  | New title. _(minLength=1)_ |
| `description` | string |  | New description; "" clears it. |
| `location` | string |  | New location; "" clears it. |
| `startTime` | string |  | New start, RFC 3339 (or YYYY-MM-DD with allDay). Give startTime and endTime together. |
| `endTime` | string |  | New end (exclusive date for all-day events: the day AFTER the last day). |
| `allDay` | boolean |  | true: startTime/endTime are YYYY-MM-DD dates. Only meaningful alongside them. |
| `timeZone` | string |  | IANA time zone, e.g. "America/New_York". _(minLength=1)_ |
| `addAttendees` | object[] |  | Guests to invite, added to the existing guest list: each an email, or {email, displayName, optional, resource, additionalGuests}. _(minItems=1, maxItems=100)_ |
| `addAttendees[].email` | string | ✅ |  _(pattern=^(?:[A-Za-z0-9_'+\-]+\.)*[A-Za-z0-9_'+\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\-]*\.)+[A-Za-z]{2,}$, format=email)_ |
| `addAttendees[].displayName` | string |  | Name shown for the guest. |
| `addAttendees[].optional` | boolean |  | true: an optional guest. |
| `addAttendees[].resource` | boolean |  | true: a resource such as a room. Only takes effect when first invited. |
| `addAttendees[].additionalGuests` | integer |  | Extra guests they bring. _(minimum=0)_ |
| `removeAttendees` | string[] |  | Emails to uninvite, removed from the existing guest list. _(minItems=1, maxItems=100)_ |
| `recurrence` | string[] |  | RFC 5545 recurrence lines, e.g. ["RRULE:FREQ=WEEKLY;BYDAY=MO,WE"]. Requires timeZone, the zone the series expands in. Omit for a one-off event. _(minItems=1, maxItems=10)_ |
| `sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |
| `googleMeet` | boolean |  | true: attach a new Google Meet link. |
| `visibility` | string (enum) |  | Who sees the event's details: the calendar's default, public, or private (attendees only). Values: `default`, `public`, `private`, `confidential`. |
| `colorId` | string |  | Event color id, "1" to "11". _(pattern=^\d{1,2}$)_ |
| `availability` | string (enum) |  | busy blocks the time on the calendar; free leaves it open. Values: `busy`, `free`. |
| `reminders` | object[] |  | Reminders replacing the calendar's defaults for this event. _(maxItems=5)_ |
| `reminders[].method` | string (enum) | ✅ |  Values: `email`, `popup`. |
| `reminders[].minutes` | integer | ✅ |  _(minimum=0, maximum=40320)_ |
| `useDefaultReminders` | boolean |  | true: the calendar's default reminders. false without reminders: none. |
| `guestPermissions` | object |  | What guests other than the organizer may do. |
| `guestPermissions.guestsCanInviteOthers` | boolean |  |  |
| `guestPermissions.guestsCanModify` | boolean |  |  |
| `guestPermissions.guestsCanSeeGuests` | boolean |  |  |
| `googleMeetUrl` | string |  | An existing Google Meet link or meeting code (abc-defg-hij) to attach. Wins over googleMeet. _(minLength=1)_ |
| `addAttachments` | object[] |  | Google Drive files to attach, added to the event's attachments. _(minItems=1, maxItems=25)_ |
| `addAttachments[].fileUrl` | string | ✅ | The file's Google Drive URL. _(format=uri)_ |
| `addAttachments[].title` | string |  | Attachment title. |
| `removeAttachments` | string[] |  | The fileUrls of attachments to remove. _(minItems=1, maxItems=25)_ |
| `scope` | string (enum) |  | For a repeating event. thisAndFollowing moves the named occurrence and every later one into a new series with this call's changes, its times and recurrence defaulting to the series' own times at that occurrence and the series' rule, and ends the original series just before it; earlier occurrences stay as they are. Only the series' organizer can do this. A startTime on another weekday moves a weekly rule on one weekday to it; pass recurrence for any other rule. Later occurrences cancelled by themselves stay cancelled, and ones changed by themselves keep their own times, title, description, and location; the named occurrence keeps its own times when this call sets none. The result's leftOnOriginalSeries lists any the new series has no date for. Name that occurrence by its id from list_event_instances as eventId, or by the series id with followingFrom. this and all (the default) act on eventId as given. Values: `this`, `thisAndFollowing`, `all`. |
| `followingFrom` | string |  | With thisAndFollowing and the series id: the start of the first occurrence to change, an RFC 3339 time, or its YYYY-MM-DD date in an all-day series. _(minLength=1)_ |

## update_events

Update several events at once; each item takes update_event's arguments except attachments (use update_event for those). Guest-list changes read each event first, so the rest of every guest list is kept. Up to 50 items per call, sent as one Calendar batch. Returns succeeded and failed counts and one result per item, in order, with its index, ok, status, and the event or the error; a failed item does not stop the others.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `items` | object[] | ✅ | The updates, each with update_event's arguments and its own eventId. _(minItems=1, maxItems=50)_ |
| `items[].calendarId` | string |  | Calendar id from list_calendars (usually an email address). Default: "primary", the user's own calendar. _(minLength=1)_ |
| `items[].eventId` | string | ✅ | Event id from list_events or the create_event response. _(minLength=1)_ |
| `items[].summary` | string |  | New title. _(minLength=1)_ |
| `items[].description` | string |  | New description; "" clears it. |
| `items[].location` | string |  | New location; "" clears it. |
| `items[].startTime` | string |  | New start, RFC 3339 (or YYYY-MM-DD with allDay). Give startTime and endTime together. |
| `items[].endTime` | string |  | New end (exclusive date for all-day events: the day AFTER the last day). |
| `items[].allDay` | boolean |  | true: startTime/endTime are YYYY-MM-DD dates. Only meaningful alongside them. |
| `items[].timeZone` | string |  | IANA time zone, e.g. "America/New_York". _(minLength=1)_ |
| `items[].addAttendees` | object[] |  | Guests to invite, added to the existing guest list: each an email, or {email, displayName, optional, resource, additionalGuests}. _(minItems=1, maxItems=100)_ |
| `items[].addAttendees[].email` | string | ✅ |  _(pattern=^(?:[A-Za-z0-9_'+\-]+\.)*[A-Za-z0-9_'+\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\-]*\.)+[A-Za-z]{2,}$, format=email)_ |
| `items[].addAttendees[].displayName` | string |  | Name shown for the guest. |
| `items[].addAttendees[].optional` | boolean |  | true: an optional guest. |
| `items[].addAttendees[].resource` | boolean |  | true: a resource such as a room. Only takes effect when first invited. |
| `items[].addAttendees[].additionalGuests` | integer |  | Extra guests they bring. _(minimum=0)_ |
| `items[].removeAttendees` | string[] |  | Emails to uninvite, removed from the existing guest list. _(minItems=1, maxItems=100)_ |
| `items[].recurrence` | string[] |  | RFC 5545 recurrence lines, e.g. ["RRULE:FREQ=WEEKLY;BYDAY=MO,WE"]. Requires timeZone, the zone the series expands in. Omit for a one-off event. _(minItems=1, maxItems=10)_ |
| `items[].sendUpdates` | string (enum) |  | Who receives email notifications about this change: all guests (default), externalOnly (guests outside the user's domain), or none. Values: `all`, `externalOnly`, `none`. _(default=all)_ |
| `items[].googleMeet` | boolean |  | true: attach a new Google Meet link. |
| `items[].visibility` | string (enum) |  | Who sees the event's details: the calendar's default, public, or private (attendees only). Values: `default`, `public`, `private`, `confidential`. |
| `items[].colorId` | string |  | Event color id, "1" to "11". _(pattern=^\d{1,2}$)_ |
| `items[].availability` | string (enum) |  | busy blocks the time on the calendar; free leaves it open. Values: `busy`, `free`. |
| `items[].reminders` | object[] |  | Reminders replacing the calendar's defaults for this event. _(maxItems=5)_ |
| `items[].reminders[].method` | string (enum) | ✅ |  Values: `email`, `popup`. |
| `items[].reminders[].minutes` | integer | ✅ |  _(minimum=0, maximum=40320)_ |
| `items[].useDefaultReminders` | boolean |  | true: the calendar's default reminders. false without reminders: none. |
| `items[].guestPermissions` | object |  | What guests other than the organizer may do. |
| `items[].guestPermissions.guestsCanInviteOthers` | boolean |  |  |
| `items[].guestPermissions.guestsCanModify` | boolean |  |  |
| `items[].guestPermissions.guestsCanSeeGuests` | boolean |  |  |
| `items[].googleMeetUrl` | string |  | An existing Google Meet link or meeting code (abc-defg-hij) to attach. Wins over googleMeet. _(minLength=1)_ |
