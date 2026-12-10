"""Report syntax problems without importing the app or writing bytecode."""

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    files = sorted((root / "src").rglob("*.py"))
    errors = []

    if not files:
        errors.append("No Python files found in src; check the project layout.")

    for path in files:
        relative = path.relative_to(root)
        try:
            compile(path.read_bytes(), str(relative), "exec")
        except SyntaxError as error:
            errors.append(f"{relative}:{error.lineno}: {error.msg}")
        except (OSError, UnicodeError) as error:
            errors.append(f"{relative}: could not check file: {error}")

    if errors:
        message = "Python syntax check FAILED:\n" + "\n".join(errors)
        message += "\nReport these problems; do not claim the syntax check passed."
    else:
        message = f"Python syntax check PASSED ({len(files)} file(s) in src)."

    message += "\nThis checks syntax only, not runtime behavior or correctness."
    print(json.dumps({"type": "progress", "message": message}))
    # Successful delivery of a diagnostic is not the same as passing the check.
    print(json.dumps({"additionalContext": message}))


if __name__ == "__main__":
    main()
