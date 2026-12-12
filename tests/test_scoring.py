import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/exam-prep/scripts/check_exam.py"
PREVIEW = ROOT / "examples/mini-course/preview"
EXAM = PREVIEW / "mock-exam-01.rubric.json"
PARTIAL = PREVIEW / "partial-scores.json"
SUPPLEMENT = PREVIEW / "supplement-scores.json"


class ExamCheckTests(unittest.TestCase):
    def check(self, *submissions, exam=EXAM, success=True):
        with tempfile.TemporaryDirectory() as folder:
            def materialize(data, name):
                if isinstance(data, Path):
                    return str(data)
                path = Path(folder) / name
                raw = data if isinstance(data, str) else json.dumps(data)
                path.write_text(raw, encoding="utf-8-sig")
                return str(path)

            command = [sys.executable, str(SCRIPT), materialize(exam, "exam.json")]
            for index, scores in enumerate(submissions):
                command.extend(["--scores", materialize(scores, f"scores-{index}.json")])
            result = subprocess.run(command, capture_output=True, text=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr

    def test_mini_course_two_deliveries_and_retries(self):
        self.assertIn("25 min (3 reserved)", self.check())
        first = self.check(PARTIAL)
        self.assertIn("7/10", first)
        self.assertIn("10 points (2(1), 2(2), 2(3))", first)
        self.assertNotIn("Final", first)
        complete = self.check(PARTIAL, SUPPLEMENT)
        self.assertIn("Final: 16/20", complete)
        self.assertEqual(complete, self.check(SUPPLEMENT, PARTIAL, PARTIAL))

    def test_zero_counts_and_null_is_pending(self):
        first = json.loads(PARTIAL.read_text(encoding="utf-8"))
        unknown = {**first, "scores": {"1(3)": None}}
        self.assertIn("Nothing graded yet", self.check(unknown))
        self.assertEqual(self.check(first, unknown), self.check(first))
        zero = {**first, "scores": {"1(3)": 0}}
        self.assertIn("Graded: 0/3", self.check(unknown, zero))

    def test_exam_checks_each_level_of_the_budget(self):
        for key, value, message in [
            ("steps", [1, 2], "1(1).steps"),
            ("parts", {}, "1"),
            ("points", 8, "1.parts"),
            ("total_points", 21, "Exam points"),
            ("reserve_minutes", 4, "Minutes"),
            ("duration_minutes", 24, "Minutes"),
        ]:
            with self.subTest(key=key):
                exam = json.loads(EXAM.read_text(encoding="utf-8"))
                question = exam["questions"]["1"]
                if key == "steps":
                    question["parts"]["1(1)"][key] = value
                elif key in question:
                    question[key] = value
                else:
                    exam[key] = value
                self.assertIn(message, self.check(exam=exam, success=False))

    def test_rejects_unknown_ids_invalid_scores_and_mixed_attempts(self):
        first = json.loads(PARTIAL.read_text(encoding="utf-8"))
        for change in [
            {"exam_id": "another-paper"}, {"attempt_id": "retake"},
            {"scores": {"1": 7}}, {"scores": {"3(1)": None}},
            {"scores": {"1(3)": 2}}, {"scores": {"2(1)": 4}},
            {"scores": {"2(1)": -1}}, {"scores": {"2(1)": True}},
            {"scores": {"2(1)": float("nan")}}, {"scores": {"2(1)": "3"}},
        ]:
            with self.subTest(change=change):
                self.check(first, {**first, **change}, success=False)

    def test_no_silent_duplicate_or_ambiguous_ids(self):
        repeated = '{"exam_id":"mini-linear-algebra-01-v1","attempt_id":"a","scores":{"1(1)":2,"1(1)":0}}'
        self.assertIn("Duplicate", self.check(repeated, success=False))
        for duplicate in ("2", "2(1)"):
            exam = json.loads(EXAM.read_text(encoding="utf-8"))
            parts = exam["questions"]["1"]["parts"]
            parts[duplicate] = parts.pop("1(1)")
            self.assertIn("Ambiguous", self.check(exam=exam, success=False))

    def test_fractional_marks_and_no_subquestions(self):
        exam = {
            "exam_id": "A", "total_points": 0.3, "duration_minutes": 1, "reserve_minutes": 0,
            "questions": {"1": {"minutes": 1, "points": 0.3, "steps": [0.1, 0.2]}},
        }
        scores = {"exam_id": "A", "attempt_id": "first", "scores": {"1": 0.25}}
        self.assertIn("Final: 0.25/0.3", self.check(scores, exam=exam))


if __name__ == "__main__":
    unittest.main()
