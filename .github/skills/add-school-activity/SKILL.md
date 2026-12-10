---
name: add-school-activity
description: Add a new extracurricular activity to the school activities app. Use when asked to add a school activity, club, or class.
---

# Add a school activity

## Gather the details

Collect the activity name, description, schedule, and maximum participant count.
Ask for any missing details before editing. Require non-empty text and a positive
whole number for the participant limit.

## Add the activity

1. Read `AGENTS.md` and the `activities` dictionary in `src/app.py`.
2. Check for an existing name, ignoring case and surrounding whitespace. If one
   exists, ask whether the user wants to update it instead; do not overwrite it.
3. Add one entry to `activities`, following the existing formatting and fields:
   `description`, `schedule`, `max_participants`, and `participants`.
4. Start with an empty `participants` list. Never add real student information.
5. Keep existing activities, endpoints, and frontend behavior unchanged. No new
   dependencies or frontend changes are needed.

## Check and explain

- Check that `GET /activities` returns the new entry with the requested details
  and an empty participant list, and that existing entries are unchanged.
- Start the app using `src/README.md` and confirm the new activity appears on the
  website with its schedule and available places.
- Explain what changed and report any checks that could not be performed.
- Remind the user that runtime signups reset on restart. The new activity remains
  because it is defined in source code.
