import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


HOOK = Path(__file__).resolve().parents[1] / ".github" / "hooks" / "check_python_syntax.py"


class SyntaxHookTests(unittest.TestCase):
    def run_hook(self, sources):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / ".github" / "hooks" / HOOK.name
            script.parent.mkdir(parents=True)
            shutil.copyfile(HOOK, script)
            for name, content in sources.items():
                path = root / "src" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)

            before = {path.relative_to(root): path.read_bytes()
                      for path in root.rglob("*") if path.is_file()}
            result = subprocess.run(
                [sys.executable, "-B", str(script)],
                input='{"toolName": "apply_patch", "toolArgs": {}}',
                text=True, capture_output=True, cwd=script.parent, check=True,
                timeout=10,
            )
            after = {path.relative_to(root): path.read_bytes()
                     for path in root.rglob("*") if path.is_file()}

        self.assertEqual(before, after)
        self.assertEqual(result.stderr, "")
        progress, output = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual(progress["type"], "progress")
        self.assertEqual(progress["message"], output["additionalContext"])
        return output["additionalContext"]

    def test_valid_files_are_checked_without_execution(self):
        message = self.run_hook({
            "app.py": b"raise RuntimeError('must not execute')\n",
            "nested/helper.py": b"import nonexistent_demo_module\n",
        })
        self.assertIn("PASSED (2 file(s)", message)

    def test_syntax_errors_include_file_and_line(self):
        for content in (b"if True\n    pass\n", b"return 1\n", b"value = '\xff'\n"):
            with self.subTest(content=content):
                message = self.run_hook({"app.py": content})
                self.assertIn("FAILED", message)
                self.assertIn("app.py:1:", message)

    def test_missing_source_files_are_reported(self):
        message = self.run_hook({})
        self.assertIn("FAILED", message)
        self.assertIn("No Python files found", message)


if __name__ == "__main__":
    unittest.main()
