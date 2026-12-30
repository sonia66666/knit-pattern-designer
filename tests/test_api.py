"""HTTP smoke tests for the services started by Docker Compose."""

import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import UUID


PATTERN_URL = os.environ.get("PATTERN_URL", "http://localhost:8000")
YARN_URL = os.environ.get("YARN_URL", "http://localhost:8001")


def request_json(url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {} if data is None else {"Content-Type": "application/json"}
    with urlopen(Request(url, data=data, headers=headers), timeout=10) as response:
        return json.load(response)


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.pattern = {
            "name": "Test pattern",
            "width": 2,
            "height": 2,
            "palette": {"a": "#FFFFFF", "b": "#000000"},
            "rows": [["a", "b"], [None, "a"]],
        }

    def test_health(self):
        for base_url in (PATTERN_URL, YARN_URL):
            with self.subTest(base_url=base_url):
                self.assertEqual(request_json(f"{base_url}/health"), {"status": "ok"})

    def test_valid_pattern(self):
        result = request_json(f"{PATTERN_URL}/patterns/validate", self.pattern)
        self.assertEqual(result, {
            "valid": True, "name": "Test pattern", "width": 2,
            "height": 2, "used_color_count": 2,
        })

    def test_create_pattern(self):
        project = request_json(f"{PATTERN_URL}/patterns", self.pattern)
        self.assertEqual(UUID(project.pop("id")).version, 4)
        self.assertEqual(project, self.pattern)

    def test_invalid_patterns(self):
        cases = {
            "height": {"rows": [["a", "b"]]},
            "width": {"rows": [["a"], [None, "a"]]},
            "unknown color": {"rows": [["a", "missing"], [None, "a"]]},
            "invalid hex": {"palette": {"a": "red", "b": "#000000"}},
        }
        for name, changes in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(HTTPError) as error:
                    request_json(f"{PATTERN_URL}/patterns/validate", self.pattern | changes)
                self.assertEqual(error.exception.code, 422)
                error.exception.close()


if __name__ == "__main__":
    unittest.main()
