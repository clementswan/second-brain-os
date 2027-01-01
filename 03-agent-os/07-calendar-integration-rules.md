---
type: guide
status: active
share: shareable
created: 2026-12-20
updated: 2027-01-01
---

# Second Brain Calendar Integration Rules (Generic)

Rules for letting an assistant read and edit a calendar for its owner, kept narrow on purpose. Fill in the bracketed parts for a real setup. Companion notes: [Second Brain Standards (Generic)](../02-vault-architecture/02-standards.md) and [Second Brain Operational Handoff (Generic)](06-operational-handoff.md).

## What the connection may do

- Read calendars and events.
- Create and edit events.
- It may not change calendar sharing or permissions, delete a calendar, or delete an event, except to delete an uneditable event automatically added from email after creating its replacement, as described under "One source of truth for calendar events".

Grant only the smallest permission scopes that cover those actions: event read and write, plus a read-only calendar list. Reject the broad calendar scope, any sharing or permission scope, and scopes for mail, files, contacts, documents or spreadsheets. If the assistant's platform offers a broad one-click authorization, do not use it for this connection.

## Secret boundary

Never store the client secret, refresh token, access token or authorization code in the vault, in version control, in prompts, in reports or in logs. Keep the runtime credential files on the machine that runs the assistant, readable only by their owner (file mode 600). Destroy any one-time handoff key after use.

## Current state (fill in)

- Connected account: [the owner's workspace account, no addresses in shared copies].
- Granted scopes: [list].
- Assistant service status after the last restart: [running or not].
- Number of calendars visible: [N]. Role on each: owner, writer or reader.
- Date last verified: [date].

## Verification record (template)

Record each check as a dated line:

- The provider accepted the token exchange.
- The token held exactly the approved scopes.
- A live call listed the expected number of calendars.
- Each calendar showed the expected role, and read-only calendars could not be changed.
- Credential files had the expected owner and mode.
- The one-time handoff key was destroyed.
- The assistant's service reported healthy after restart.

## One source of truth for calendar events

This is a fleet-wide rule for every assistant that writes to the owner's calendars.

- Personal and work calendars stay separate, but each event lives on exactly one calendar.
- Assistants never create a duplicate of an existing event, including events automatically added from email (such as Gmail). They put notes and checklists on the existing event.
- If an assistant needs to add notes or a checklist to an event that was automatically added from email (such as Gmail), which cannot be edited, it creates its own event with those notes and deletes the automatic one. Automatic events that need no notes are left alone. This is the only exception to the rule against deleting events.
- The dashboard flags possible duplicates.

## Write rules

- Get the owner's confirmation immediately before an event is created or updated.
- Show the target calendar, title, date, start time, end time, time zone, location and attendees before the write.
- Treat attendee changes as external communication and confirm them explicitly.
- Do not change sharing, permissions, ownership or subscriptions.
- Do not broaden the credential to mail, files, contacts, documents or spreadsheets.
- Do not delete events or calendars through this integration. The only exception is deleting an uneditable event automatically added from email after creating its replacement, as described under "One source of truth for calendar events".
