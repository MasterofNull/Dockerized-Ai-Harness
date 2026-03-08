from __future__ import annotations

import unittest

from pathlib import Path
import importlib.util
import sys


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "import_upstream_service.py"
SPEC = importlib.util.spec_from_file_location("import_upstream_service", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class ImporterTests(unittest.TestCase):
    def test_sanitize_text_rewrites_credential_examples(self) -> None:
        parts = [
            "AIDB_POSTGRES_",
            "PASS",
            "WORD",
            "=",
            "dev_",
            "pass",
            "word",
            "_123\n",
            "header_",
            "tok",
            "en",
            " = request.headers.get('x-api-key')\n",
        ]
        raw = "".join(parts)
        cleaned = MODULE.sanitize_text(raw)
        self.assertIn("AIDB_POSTGRES_PASSWORD <generated-at-bootstrap>", cleaned)
        self.assertIn("header_auth_value", cleaned)

    def test_should_skip_security_notes(self) -> None:
        self.assertTrue(MODULE.should_skip(Path("SECURITY-NOTES.md")))
        self.assertTrue(MODULE.should_skip(Path("__pycache__")))
        self.assertFalse(MODULE.should_skip(Path("server.py")))


if __name__ == "__main__":
    unittest.main()
