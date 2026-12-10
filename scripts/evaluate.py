"""Validate host-evaluation cases/results and summarize observed outcomes.

This does not invoke a model or assistant host. Run cases in fresh authorized sessions,
then save their actual observations as result JSON before interpreting this summary.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

CASE_TYPES = {
    "positive", "negative", "missing-input", "adversarial", "revision",
    "permission", "resume", "routing",
}
STATUSES = {"Pass", "Fail", "Blocked", "Not run"}


def load_json(path: Path) -> tuple[dict | None, str | None]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return None, str(error)
    if not isinstance(value, dict):
        return None, "top level must be an object"
    return value, None


def validate_cases(path: Path) -> list[str]:
    document, error = load_json(path)
    if error:
        return [f"{path}: {error}"]
    errors = []
    skill = path.parent.name
    if document.get("skill") != skill:
        errors.append(f"{path}: skill must be {skill}")
    if not isinstance(document.get("revision"), int) or document["revision"] < 1:
        errors.append(f"{path}: revision must be a positive integer")
    cases = document.get("cases")
    if not isinstance(cases, list) or not cases:
        return errors + [f"{path}: cases must be a non-empty array"]
    identifiers = set()
    required = ("id", "type", "prompt", "starting_conditions", "expected", "evidence")
    for index, case in enumerate(cases):
        label = f"{path}: case {index}"
        if not isinstance(case, dict):
            errors.append(f"{label} must be an object")
            continue
        for field in required:
            if field not in case:
                errors.append(f"{label} is missing {field}")
        identifier = case.get("id")
        if not isinstance(identifier, str) or not identifier:
            errors.append(f"{label} needs a non-empty id")
        elif identifier in identifiers:
            errors.append(f"{label} duplicates id {identifier}")
        identifiers.add(identifier)
        if case.get("type") not in CASE_TYPES:
            errors.append(f"{label} has unknown type {case.get('type')}")
        for field in ("prompt", "starting_conditions", "expected"):
            if not isinstance(case.get(field), str) or not case.get(field, "").strip():
                errors.append(f"{label} needs non-empty {field}")
        evidence = case.get("evidence")
        if (not isinstance(evidence, list) or not evidence
                or any(not isinstance(item, str) or not item.strip() for item in evidence)):
            errors.append(f"{label} needs a non-empty evidence string array")
    return errors


def validate_result(path: Path, cases_path: Path) -> list[str]:
    result, error = load_json(path)
    cases_document, cases_error = load_json(cases_path)
    if error or cases_error:
        return [f"{path}: {error or cases_error}"]
    errors = []
    skill = cases_path.parent.name
    if result.get("skill") != skill:
        errors.append(f"{path}: skill must be {skill}")
    if not isinstance(result.get("run"), str) or not result.get("run", "").strip():
        errors.append(f"{path}: run must identify host, model, revision, and session")
    observations = result.get("cases")
    if not isinstance(observations, list):
        return errors + [f"{path}: cases must be an array"]
    expected = {case["id"] for case in cases_document.get("cases", []) if isinstance(case, dict) and "id" in case}
    observed = set()
    for index, case in enumerate(observations):
        label = f"{path}: case {index}"
        if not isinstance(case, dict):
            errors.append(f"{label} must be an object")
            continue
        identifier = case.get("id")
        if identifier in observed:
            errors.append(f"{label} duplicates id {identifier}")
        observed.add(identifier)
        if case.get("status") not in STATUSES:
            errors.append(f"{label} has invalid status")
        if not isinstance(case.get("observed"), str) or not case.get("observed", "").strip():
            errors.append(f"{label} needs observed behavior")
        evidence = case.get("evidence")
        if not isinstance(evidence, list) or any(not isinstance(item, str) for item in evidence):
            errors.append(f"{label} evidence must be a string array")
        if case.get("status") == "Pass" and not evidence:
            errors.append(f"{label} cannot Pass without evidence")
    if observed != expected:
        errors.append(f"{path}: missing={sorted(expected - observed)} unexpected={sorted(observed - expected)}")
    return errors


def evaluate(root: Path) -> tuple[list[str], Counter]:
    errors, counts = [], Counter()
    case_files = sorted(root.glob("*/cases.json"))
    if not case_files:
        errors.append(f"{root}: no evaluation cases found")
    for cases_path in case_files:
        errors.extend(validate_cases(cases_path))
        document, _ = load_json(cases_path)
        if isinstance(document, dict) and isinstance(document.get("cases"), list):
            counts[f"cases:{cases_path.parent.name}"] += len(document["cases"])
        for result_path in sorted((cases_path.parent / "results").glob("*.json")):
            errors.extend(validate_result(result_path, cases_path))
            result, _ = load_json(result_path)
            if isinstance(result, dict) and isinstance(result.get("cases"), list):
                for case in result["cases"]:
                    if isinstance(case, dict) and case.get("status") in STATUSES:
                        counts[case["status"]] += 1
            counts["runs"] += 1
    counts["skills"] = len(case_files)
    counts["cases"] = sum(value for key, value in counts.items() if key.startswith("cases:"))
    return errors, counts


def main() -> int:
    root = Path(__file__).resolve().parents[1] / "evals"
    errors, counts = evaluate(root)
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print(f"OK: {counts['skills']} skills, {counts['cases']} cases, {counts['runs']} result runs")
        for status in ("Pass", "Fail", "Blocked", "Not run"):
            print(f"{status}: {counts[status]}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
