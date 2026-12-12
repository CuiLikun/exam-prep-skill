#!/usr/bin/env python3
"""Check an exam's point and time budgets, then total any graded submissions."""
import argparse
from decimal import Decimal, DecimalException, Inexact, localcontext
import json
from pathlib import Path
import sys


def unique_object(pairs):
    # A repeated question number would otherwise silently replace its first score.
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_json(path):
    try:
        data = sys.stdin.read() if path == "-" else Path(path).expanduser().read_text(encoding="utf-8-sig")
        return json.loads(data, object_pairs_hook=unique_object, parse_float=Decimal, parse_int=Decimal)
    except (ValueError, DecimalException) as error:
        raise ValueError(f"{path}: {error}") from error


def fields(value, label, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = required - value.keys()
    extra = value.keys() - required - set(optional)
    if missing:
        raise ValueError(f"{label} missing {sorted(missing)}")
    if extra:
        raise ValueError(f"{label} has unknown fields {sorted(extra)}")


def identifier(value, label):
    if not isinstance(value, str) or not value.strip() or value.strip() != value:
        raise ValueError(f"{label} must be a nonempty string without surrounding spaces")
    return value


def number(value, label, *, allow_zero=False):
    if not isinstance(value, Decimal) or not value.is_finite() or value < 0 or (not allow_zero and not value):
        expected = "nonnegative" if allow_zero else "positive"
        raise ValueError(f"{label} must be a {expected} number")
    return value


def check_total(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label} adds up to {actual}, expected {expected}")


def check_steps(item, label, points):
    if "steps" not in item:
        return
    steps = item["steps"]
    if not isinstance(steps, list) or not steps:
        raise ValueError(f"{label}.steps must be a nonempty array")
    total = sum(number(step, f"{label}.steps") for step in steps)
    check_total(f"{label}.steps", total, points)


def check_exam(exam):
    """Return the scoreable IDs in paper order. Each point belongs to one ID."""
    fields(exam, "exam", {"exam_id", "total_points", "duration_minutes", "reserve_minutes", "questions"})
    identifier(exam["exam_id"], "exam_id")
    total = number(exam["total_points"], "total_points")
    duration = number(exam["duration_minutes"], "duration_minutes")
    minutes = number(exam["reserve_minutes"], "reserve_minutes", allow_zero=True)
    questions = exam["questions"]
    if not isinstance(questions, dict) or not questions:
        raise ValueError("questions must be a nonempty object")

    limits = {}
    for qid, question in questions.items():
        identifier(qid, "question ID")
        fields(question, qid, {"points", "minutes"}, {"parts", "steps"})
        points = number(question["points"], f"{qid}.points")
        minutes += number(question["minutes"], f"{qid}.minutes")
        if "parts" not in question:
            check_steps(question, qid, points)
            limits[qid] = points
            continue

        parts = question["parts"]
        if not isinstance(parts, dict) or not parts or "steps" in question:
            raise ValueError(f"{qid} needs nonempty parts with steps only on individual parts")
        subtotal = 0
        for part_id, part in parts.items():
            identifier(part_id, "part ID")
            if part_id in questions or part_id in limits:
                raise ValueError(f"Ambiguous question or part ID {part_id!r}")
            fields(part, part_id, {"points"}, {"steps"})
            limit = number(part["points"], f"{part_id}.points")
            check_steps(part, part_id, limit)
            limits[part_id] = limit
            subtotal += limit
        check_total(f"{qid}.parts", subtotal, points)

    check_total("Exam points", sum(limits.values()), total)
    check_total("Minutes including reserve", minutes, duration)
    return limits


def summarize(exam_id, limits, submissions):
    scores = {}
    attempt = None
    for submission in submissions:
        fields(submission, "submission", {"exam_id", "attempt_id", "scores"})
        if submission["exam_id"] != exam_id:
            raise ValueError(f"Expected exam_id {exam_id!r}")
        current = identifier(submission["attempt_id"], "attempt_id")
        if attempt is not None and current != attempt:
            raise ValueError("Different attempt_id values; summarize each attempt separately")
        attempt = current
        if not isinstance(submission["scores"], dict):
            raise ValueError("scores must be an object")
        for key, score in submission["scores"].items():
            if key not in limits:
                raise ValueError(f"Unknown score ID {key!r}; use the individual graded question or part")
            if score is None:
                continue
            number(score, f"scores.{key}", allow_zero=True)
            if score > limits[key]:
                raise ValueError(f"{key} exceeds its maximum of {limits[key]}")
            if key in scores and scores[key] != score:
                raise ValueError(f"Conflicting scores for {key}; reconcile before combining")
            scores[key] = score

    pending = [key for key in limits if key not in scores]
    earned = sum(scores.values())
    graded = sum(limits[key] for key in scores)
    if not pending:
        return f"{attempt} | Final: {earned}/{graded}"
    remaining = sum(limits[key] for key in pending)
    progress = f"Graded: {earned}/{graded}" if scores else "Nothing graded yet"
    return f"{attempt} | {progress}\nPending: {remaining} points ({', '.join(pending)})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exam", help="Exam plan and step marks (JSON)")
    parser.add_argument("--scores", action="append", default=[], metavar="FILE",
                        help="Graded marks for one attempt (JSON), repeatable; use - for stdin")
    args = parser.parse_args()
    try:
        with localcontext() as context:
            context.traps[Inexact] = True
            exam = read_json(args.exam)
            limits = check_exam(exam)
            lines = [f"{exam['exam_id']} | {exam['total_points']} points | "
                     f"{exam['duration_minutes']} min ({exam['reserve_minutes']} reserved)"]
            if args.scores:
                submissions = (read_json(path) for path in args.scores)
                lines.append(summarize(exam["exam_id"], limits, submissions))
            print("\n".join(lines))
    except (OSError, ValueError, DecimalException) as error:
        parser.exit(1, f"Exam check failed: {error}\n")


if __name__ == "__main__":
    main()
