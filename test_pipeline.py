import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from agents.coordinator import run
from agents.reviewer import check_reason

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads(Path(__file__).with_name("case.json").read_text())
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = Path(tmp.name) / "run.jsonl"

    def execute(self):
        return asyncio.run(run(self.case, self.log, use_kernel=False))

    def test_standard(self):
        s = self.execute()
        self.assertEqual(s["ranked"], ["C01", "C02", "C03"])
        self.assertEqual([s["profiles"][i]["score"] for i in s["ranked"]],
                         [100, 75, 60])
        self.assertEqual(s["appointments"], dict(zip(["C01", "C02"], self.case["slots"])))

    def test_shortage(self):
        self.case["slots"] = self.case["slots"][:1] * 2
        self.assertEqual(self.execute()["appointments"]["C02"], "pending")

    def test_unknown_experience_and_tie(self):
        self.case["resumes"]["C01"] = "Skills: SQL, Excel"
        s = self.execute()
        self.assertEqual(s["profiles"]["C01"]["evidence"]["experience"], (0, "unknown"))
        self.assertEqual(s["shortlist"], ["C01", "C02"])

    def test_hold(self):
        self.case["job"]["skills"]["age"] = 10
        s = self.execute()
        self.assertIn("age", s["review_flags"]["C01"])
        self.assertEqual(s["appointments"], {})
        self.assertEqual(s["trace"][-1]["agent"], "reviewer")
        self.assertTrue(check_reason("Award based on gender"))

    def test_repeated_run_appends(self):
        first = self.execute()
        second = self.execute()
        events = [json.loads(s) for s in self.log.read_text().splitlines()]
        self.assertEqual([e["run"] for e in events],
                         [first["run"]] * 5 + [second["run"]] * 5)
        self.assertNotEqual(first["run"], second["run"])
