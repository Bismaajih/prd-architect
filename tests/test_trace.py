"""Run from the repository root with python -B -m unittest discover -s tests."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills" / "prd-architect"
SCRIPT = ROOT / "scripts" / "check_trace.py"
sys.path.insert(0, str(SCRIPT.parent))
from check_trace import inspect_plan

PRD = """- R1 [must] Download the report
- AC1 [R1] Download returns one CSV
- AC2 [R1] Empty query returns no file
- R2 [later] Schedule exports"""
PLAN = """- T2 [AC2] [after=T1] Handle empty data
- T1 [AC1] [after=-] Deliver CSV"""


def check(text, handoff=False):
    return inspect_plan([("draft.md", text)], handoff)


def run_tool(*args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                          text=True, capture_output=True, check=False)


class TraceTests(unittest.TestCase):
    def test_prd_only(self):
        result = check(PRD)
        self.assertTrue(result["ok"])
        self.assertEqual(result["coverage"], {"R1": ["AC1", "AC2"]})
        self.assertEqual(result["order"], [])

    def test_handoff_needs_tasks(self):
        self.assertFalse(check(PRD, True)["ok"])

    def test_two_files_out_of_order(self):
        result = inspect_plan([("tasks", PLAN), ("prd", PRD)], True)
        self.assertTrue(result["ok"])
        self.assertEqual(result["order"], ["T1", "T2"])
        self.assertEqual(result["assignments"]["AC1"], ["T1"])

    def test_diamond(self):
        result = check(PRD + "\n" + PLAN + """
- T4 [AC1, AC2] [after=T2, T3] Check integration
- T3 [AC2] [after=T1] Check empty file""")
        self.assertTrue(result["ok"])
        self.assertEqual(result["order"][0], "T1")
        self.assertEqual(set(result["order"][1:3]), {"T2", "T3"})
        self.assertEqual(result["order"][-1], "T4")

    def test_no_records_or_only_deferred(self):
        for text in ("", "# Report", "- R9 [later] Archive", "- AC1 [R9] Missing"):
            with self.subTest(text=text):
                self.assertFalse(check(text)["ok"])

    def test_duplicate_across_files(self):
        result = inspect_plan([("one", PRD), ("two", "- AC1 [R1] Duplicate")])
        self.assertFalse(result["ok"])
        self.assertIn("one:2", result["errors"][0])
        self.assertIn("two:1", result["errors"][0])

    def test_broken_links(self):
        for line in ("- R3 [must] Orphan", "- AC3 [R5] Missing",
                     "- AC3 [R2] Deferred", "- T3 [AC4] [after=-] Absent",
                     "- T3 [AC1] [after=T9] Unknown", "- T3 [AC1,AC1] [after=-] Repeat",
                     "- T3 [AC1] [after=T1,T1] Twice", "- T1 [AC2] [after=-] Duplicate"):
            with self.subTest(line=line):
                result = check("\n".join([PRD, PLAN, line]))
                self.assertFalse(result["ok"])
                self.assertFalse(result["order"])

    def test_partial_task_coverage(self):
        result = check(PRD + "\n- T1 [AC1] [after=-] CSV")
        self.assertFalse(result["ok"])
        self.assertIn("AC2", result["errors"][0])

    def test_cycles(self):
        for dep in ("T1", "T2"):
            with self.subTest(dep=dep):
                result = check(PRD + "\n" + PLAN.replace("after=-", "after=" + dep))
                self.assertFalse(result["ok"])
                self.assertFalse(result["order"])
                self.assertTrue(any("cycle" in error for error in result["errors"]))

    def test_invalid_records(self):
        for record in ("- R0 [must] Zero", "- R03 [must] Leading zero",
                       "- AC7 [R1]   ", "- T2 [AC2] Bad", "- R3 [soon] Wrong",
                       "- ac3 [R1] Lowercase", "  - R4 [must] Nested", "* R3 [must] Star"):
            with self.subTest(record=record):
                self.assertFalse(check(PRD + "\n" + record)["ok"])

    def test_unfilled_template(self):
        template = (ROOT / "assets" / "prd.md").read_text(encoding="utf-8")
        self.assertFalse(check(template)["ok"])
        for value in ("TBD", "[fill later]", "todo"):
            result = check(PRD.replace("Download the report", value))
            self.assertFalse(result["ok"])
        self.assertTrue(check(PRD.replace("Download the report", "[Admin] Download"))["ok"])

    def test_fenced_examples_and_ordinary_prose(self):
        fence = chr(96) * 4
        extra = ["- Review the goal", "- AC power", "- Team approval",
                 fence + "md", fence[:3], PRD, fence, "~~~", PRD, "~~~~"]
        self.assertTrue(check("\n".join([PRD] + extra))["ok"])
        self.assertFalse(check(PRD + "\n~~~\n" + PRD)["ok"])

    def test_shipped_example(self):
        result = run_tool(ROOT / "references" / "example.md", "--handoff", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        parsed = json.loads(result.stdout)
        self.assertEqual(parsed["counts"], {"must": 2, "later": 1, "checks": 4, "tasks": 2})
        self.assertEqual(parsed["order"], ["T1", "T2"])

    def test_cli_codes_and_read_only(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "my test.md"
            self.assertEqual(run_tool(path).returncode, 2)
            path.write_bytes(b"\xff")
            self.assertEqual(run_tool(path, "--json").returncode, 2)
            data = PRD.replace("\n", "\r\n").encode("utf-8-sig")
            path.write_bytes(data)
            self.assertEqual(run_tool(path).returncode, 0)
            result = run_tool(path, "--json", "--handoff")
            self.assertEqual(result.returncode, 1)
            self.assertFalse(json.loads(result.stdout)["ok"])
            self.assertEqual(path.read_bytes(), data)
            self.assertEqual(list(path.parent.iterdir()), [path])


if __name__ == "__main__":
    unittest.main()
