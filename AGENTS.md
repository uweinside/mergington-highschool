# Agent instructions

These instructions guide coding agents working in this repository.

## Project context
- This is a student-friendly school activities app.
- The FastAPI backend lives in `src/app.py`.
- The frontend uses plain HTML, CSS, and JavaScript in `src/static`.
- Activity data is stored in memory and resets when the server restarts.

## Working guidelines
- Keep changes small and easy for beginners to understand.
- Follow existing patterns; avoid new dependencies unless necessary.
- Preserve existing behavior unless the task explicitly changes it.
- Never add real student information, passwords, or API keys.
- Update `src/README.md` when setup or usage changes.

## Before finishing
- Check the affected behavior, including error cases.
- Explain what changed in plain language and state any checks not performed.

## Classroom exercise
Ask the agent to change a button label, then discuss how these instructions
shaped its approach. Edit one guideline and try another small change.
