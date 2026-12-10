# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Sign up for activities

## Getting Started

Open the repository root in VS Code, not just the `src` folder.
For local development, install Python 3 (verified with Python 3.12), VS Code,
and the recommended **Python** and **Python Debugger** extensions.
No database or Node.js installation is required.

### Local setup (Windows PowerShell)

1. Create a virtual environment and install all dependencies from the repository root:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

2. Run **Python: Select Interpreter** from the Command Palette and select
   `.venv\Scripts\python.exe`.

3. Press **F5** and choose **Launch Mergington WebApp** if prompted.
   The server runs at http://127.0.0.1:8000 and opens the website in your browser.
   Python and static-file changes trigger automatic reload. Press **Shift+F5** to stop.

   To run without debugging instead:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn src.app:app --reload --reload-include=src/static/*
   ```

   Port 8000 must be available; stop any previous instance before starting another.

### Codespaces

The dev container installs Python, the VS Code extensions, and the dependencies
automatically. Press **F5** from the repository root to launch the app.

### API documentation

   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                             |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.

## Classroom skill demo

The repository includes an `add-school-activity` Copilot skill in
`.github/skills/add-school-activity/SKILL.md`. In Copilot agent mode, try:

> Use the add-school-activity skill to add a Photography Club. Its description
> is "Learn photography basics and practice taking creative photos." It meets
> Wednesdays, 3:30 PM - 4:30 PM, with a maximum of 15 participants.

Review the proposed changes, then run the app to see the new activity.
`AGENTS.md` supplies ongoing project guidance; the skill supplies a reusable
workflow for this specific task. To demonstrate clarification, repeat the
exercise with a different club and leave out its schedule.

### Tool-selection demo

The `diagnose-school-app` skill in
`.github/skills/diagnose-school-app/SKILL.md` demonstrates choosing between code
search, terminal/API checks, and browser tools based on the problem. Try:

> Use the diagnose-school-app skill to check whether activities load correctly
> in the API and on the page. Explain your tool choices. Do not change any files.

For a different path through the workflow, ask it to check signup for a
nonexistent activity. The skill uses an isolated backend process for signup
checks, so the running demo's participant lists are not changed. Browser checks
depend on the tools available in your Copilot session; unavailable checks should
be reported, not treated as passing.
