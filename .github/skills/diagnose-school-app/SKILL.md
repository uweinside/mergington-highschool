---
name: diagnose-school-app
description: Diagnose school activities app problems by choosing code search, terminal/API checks, or browser tools. Use when activities do not load, signup fails, the page looks wrong, or the local server will not start.
---

# Diagnose the school app

Find evidence before suggesting a fix. This skill diagnoses problems; do not
edit files unless the user also asks for a fix.

## 1. Understand the symptom

Read `AGENTS.md` and `src/README.md`. Collect the expected behavior, actual
behavior, and steps to reproduce. Ask for missing details rather than inventing
an error. Never request real student information.

## 2. Choose the next tool

Use the smallest check that can answer the current question. Briefly explain
why you chose it, and use the actual tools available in the session.

| Question | Tool choice | What to inspect |
| --- | --- | --- |
| Where is the behavior implemented? | Code search, then file reader | Routes and data in `src/app.py`; rendering and signup in `src/static/app.js`; markup and styles in `src/static` |
| Is the server responding? | Terminal HTTP request | Status and body from `GET http://127.0.0.1:8000/activities`; in PowerShell, use `Invoke-WebRequest` |
| Will the backend work without a running server? | Terminal with the project's Python interpreter and FastAPI `TestClient` | Import `app` from `src.app` in a fresh process and exercise its routes |
| Does the API work but the page fail? | Browser tools, if available | Rendered page, console errors, and network requests |
| Why will the server not start? | Terminal output and file reader | Startup error and the setup instructions; do not assume every failure is a missing dependency |

Discover optional tools before using them. If browser tools are unavailable,
report that limitation and continue with API and source checks; do not claim
that reading HTML proves the page renders correctly.

## 3. Follow the evidence

- If the server cannot be reached, check startup output. Start a local instance
  using the documented command only when needed. Do not stop or replace someone
  else's server. If the port is occupied, use a free port and check that URL.
- For activity-loading problems, check that `GET /activities` returns status
  200 and a JSON object containing descriptions, schedules, participant limits,
  and participant lists. If it does, inspect the frontend next.
- For signup problems, use `TestClient` in a fresh process so checks cannot
  change a running classroom demo. Use only a synthetic address such as
  `demo@example.com`. Check that a valid signup adds one participant and that
  an unknown activity returns 404 with `detail: "Activity not found"`.
- For visual problems, inspect `index.html` and `styles.css`, then reproduce in
  the browser when available. API success alone does not verify appearance.
- Compare observed behavior with the user's expectation. Do not assume capacity
  limits or duplicate-signup prevention are implemented just because the UI
  displays available places.
- Stop once the symptom is explained by evidence. Do not install new tools,
  change dependencies, or expand the investigation to unrelated issues.

## 4. Report and clean up

Report the symptom, tools chosen and why, observed results, likely cause, and
smallest recommended fix. Separate confirmed facts from hypotheses and list
checks not performed. Stop only processes you started for this investigation,
using their specific process IDs.

Include a "Hook feedback" line in the final report:
- If automatic hook output was observed, quote its result.
- Otherwise, say "Automatic syntax-hook execution was not confirmed."
- Explain that syntax checks do not verify API or browser behavior.
- Do not describe a manually run checker as automatic hook execution.
