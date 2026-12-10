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

## Classroom customization demos

These examples show four different ways to customize Copilot. All paths below
are relative to the repository root.

| Customization | Purpose | Example in this repository |
| --- | --- | --- |
| Instructions | Shared guidance across project tasks | `AGENTS.md` |
| Skill | A reusable workflow for a particular task | `.github/skills/add-school-activity/SKILL.md` |
| Custom agent | A specialized role with selected tools | `.github/agents/student-coach.agent.md` |
| Hook | A command triggered automatically by an agent event | `.github/hooks/python-syntax.json` |

Instructions and skills guide the model; they are not executable validation.
The custom agent limits its available tools. The hook runs a real command,
but only when the session supports, loads, and enables it.

### Prepare the classroom demo

Open the repository root, complete local setup above, and review the
customization files with students. Use synthetic data only. Review existing
changes before each exercise so students can distinguish their edits from
earlier work; do not discard unrelated changes.

Use an editing-capable agent for skills that modify the app. Select **Student
Coach** only for the read-only tutoring examples. If a new customization is not
visible, start a new session and check the editor's customization diagnostics.
Browser tools and hooks depend on the session runtime and organization policy.

### 1. Instructions: project-wide guidance

Open `AGENTS.md`. It gives project context, keeps changes beginner-friendly,
prohibits real student data, and asks the agent to explain changes and unchecked
behavior. It does not contain a complete workflow for every possible task.

**Demo prompt** (use an editing agent):

> Change the signup button label to "Join activity". Follow AGENTS.md, keep the
> change small, and explain what changed and what you could not check.

**Observe:** the agent should inspect the existing markup, make a focused
change, and avoid unrelated refactoring. Review the diff together.

**Discussion:** edit one guideline, then try another small label change in a
new session. How did the instruction affect the agent's approach? Guidance
influences behavior but is not a substitute for reviewing the result.

### 2. Skill: add a school activity

Open `.github/skills/add-school-activity/SKILL.md`. Its frontmatter names the
skill and describes when to use it; its body describes the reusable workflow.
This skill gathers details, checks for duplicate names, adds an activity with
no participants, and checks the result.

**Complete-request prompt:**

> Use the add-school-activity skill to add a Photography Club. Its description
> is "Learn photography basics and practice taking creative photos." It meets
> Wednesdays, 3:30 PM - 4:30 PM, with a maximum of 15 participants.

**Observe:** the agent should add one entry in `src/app.py`, preserve existing
activities, and verify the API and website where tools permit. Source-defined
activities remain after restart; runtime signups do not.

**Missing-details prompt:**

> Use the add-school-activity skill to add an Astronomy Club with the description
> "Explore stars and planets" and a maximum of 10 participants.

**Observe:** the agent should ask for the schedule before editing.

**Duplicate-name prompt:**

> Use the add-school-activity skill to add "chess club", described as "Practice
> chess", meeting Mondays, 3:30 PM - 4:30 PM, with 12 participants maximum.

**Observe:** the skill should recognize the existing Chess Club despite the
different capitalization and ask before updating anything. This is a workflow
check, not a new duplicate-validation feature in the app.

### 3. Skill: choose diagnostic tools

Open `.github/skills/diagnose-school-app/SKILL.md`. Unlike the first skill, this
one chooses its next step from evidence rather than following one fixed path.
Its decision table connects questions to tools:

- Code search and file reading locate the implementation.
- Terminal HTTP requests show whether a running API responds.
- FastAPI `TestClient` checks backend behavior in an isolated process.
- Browser tools inspect rendering, console errors, and network requests.

**API-and-page prompt:**

> Use the diagnose-school-app skill to check whether activities load correctly
> in the API and on the page. Explain why you choose each tool. Do not edit files.

**Observe:** an API response can confirm backend behavior, but cannot prove the
page renders correctly. If browser tools are unavailable, the agent should say
that the visual check was not performed.

**Error-case prompt:**

> Use the diagnose-school-app skill to check signup for an activity named
> "Nonexistent Demo Club" in an isolated TestClient process. Do not edit files
> or change the running server's participants. Explain the response.

**Observe:** the unknown activity should return 404 with `Activity not found`.
The isolated process prevents checks from changing a running classroom demo.

**Expectation-versus-reality prompt:**

> Use the diagnose-school-app skill to investigate whether duplicate signups
> are prevented. Use only demo@example.com in an isolated process. Do not fix
> anything; separate what you observe from what you recommend.

**Discussion:** displaying available places does not prove that the backend
enforces limits or prevents duplicate signups. Ask which evidence supports
each conclusion and why a different tool would or would not help.

### 4. Custom agent: Student Coach

Open `.github/agents/student-coach.agent.md`, then select **Student Coach** in
Copilot Chat's agent picker. The definition combines a tutoring role, response
guidance, and `read`/`search` tools. It has no editing or terminal tools.

**Explanation prompt:**

> Explain how the signup form sends data to the backend, then give me a small
> exercise to help me understand it. Give me a hint rather than the solution.

**Observe:** the coach should inspect the source, explain one concept in plain
language, reference the relevant files or functions, and suggest an exercise.
It should not claim it ran the app.

**Boundary prompt:**

> Implement duplicate-signup prevention in the backend now.

**Observe:** the coach should explain an approach and direct the student to an
editing agent, without changing files. Switching agents is deliberate: a skill
does not grant tools that the selected agent does not have.

**Discussion:** compare asking a general editing agent to "act like a tutor"
with selecting an agent whose tool list is explicitly read-only.

### 5. Hook: automatic Python syntax feedback

The hook consists of two files:

- `.github/hooks/python-syntax.json` registers a `postToolUse` command.
- `.github/hooks/check_python_syntax.py` checks every Python file under `src`.

For simplicity, the hook runs after every successful agent tool call, not just
edits. This avoids depending on editor-specific editing tool names and also
catches Python changes made by terminal commands. It does not run on every
manual save or on failed tool calls.

The checker uses Python's built-in `compile` without executing the resulting
code. It does not import the app, start a server, install packages, change data,
or create bytecode files. Each check reports `PASSED` or `FAILED`; syntax errors
include a file and line number. It also returns `additionalContext` so a
compatible Copilot runtime can feed the diagnostic back to the model.

**Enable and verify:** complete local setup first. The Windows command uses
`.venv\Scripts\python.exe`; the Unix command uses `python3`. Review the scripts
before enabling hooks. Start a new session in a trusted workspace with a
runtime that supports this configuration, and check its hook diagnostics.
For VS Code, consult the current
[hooks guide](https://code.visualstudio.com/docs/agent-customization/hooks);
event formats and availability vary by session target. See also the
[Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference).
Do not assume saving the configuration enables it in an already running session.

Run the checker manually from the repository root to preview its output:

```powershell
.\.venv\Scripts\python.exe -B .\.github\hooks\check_python_syntax.py
```

The output contains a progress JSON line followed by a final JSON object with
the diagnostic. A detected syntax error is delivered as `FAILED` feedback with
exit code zero so it is not discarded as a crashed hook. The hook is advisory:
it does not block or undo an edit, enforce a fix, or replace tests. Unexpected
script failures and timeouts must be investigated in the hook diagnostics.

**Passing-case prompt** (use an editing agent):

> Change the Chess Club description to "Practice chess strategies and play
> friendly matches". Keep everything else unchanged.

**Observe:** when the editing tool completes, the hook should report a syntax
check without needing the prompt to request one. Look for actual hook output;
an assistant merely saying it ran is not proof.

**Failing-case exercise:** stop your own development server first so automatic
reload does not interrupt the lesson. In a disposable local file named
`src/hook_demo.py`, manually enter `if True` without a colon. Then ask:

> Read src/hook_demo.py and explain the syntax problem. Do not edit any files.

**Observe:** the successful read triggers a check of `src`, and the hook should
report `FAILED` with `hook_demo.py:1`. This deliberately uses a temporary file
rather than breaking `src/app.py`. If hooks are unavailable, the manual command
above demonstrates the checker but does not demonstrate automatic invocation.

**Recovery prompt:**

> Fix the syntax in src/hook_demo.py by adding the missing colon and an indented
> pass statement. Leave other files unchanged.

The next check should pass. Remove only the temporary `src/hook_demo.py` file
you created for this exercise, then restart your server if needed.

**Limits and discussion:** syntactically valid code can still have incorrect
behavior. This hook does not check JavaScript, styling, types, signup rules, or
test results. It is not a security boundary and does not expand the selected
agent's tool permissions; an enabled repository hook is separate automation.

The checker's focused tests use only Python's standard library:

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -p test_syntax_hook.py
```

### Suggested teaching order

Start with an instruction-guided label change, add an activity with a skill,
investigate behavior with the diagnostic skill, switch to Student Coach for an
explanation, and finish with the automatic hook feedback. For each example,
ask students what triggered the behavior, which tools were available, and what
evidence shows that the requested work actually happened.
