"""Read-only structural checks for the optional PRD list format."""
import argparse
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re
import sys

NUMBER = r"[1-9][0-9]*"
CHECKS = rf"AC{NUMBER}(?:, *AC{NUMBER})*"
DEPS = rf"T{NUMBER}(?:, *T{NUMBER})*"
PATTERNS = (
    re.compile(rf"- (R{NUMBER}) \[(must|later)\] (\S.*)"),
    re.compile(rf"- (AC{NUMBER}) \[(R{NUMBER})\] (\S.*)"),
    re.compile(rf"- (T{NUMBER}) \[({CHECKS})\] \[after=(-|{DEPS})\] (\S.*)"),
)
PREFIX = re.compile(r"^[-*+] +(?:AC|R|T)(?:[0-9]| +[0-9])", re.IGNORECASE)
FENCE = re.compile(r"^ {0,3}(```+|~{3,})")
PLACEHOLDER = re.compile(r"\[[^\[\]]*\]|TODO|TBD", re.IGNORECASE)


def records(source, text, errors):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        location = f"{source}:{n}"
        if fence:
            if fence.fullmatch(line):
                fence = None
            continue
        marker = FENCE.match(line)
        if marker:
            # The closing fence must match the opening character and minimum width.
            fence = re.compile(r" {0,3}" + marker[1] + marker[1][0] + r"*\s*")
            continue
        if not PREFIX.match(line.lstrip()):
            continue
        for pattern in PATTERNS:
            match = pattern.fullmatch(line.rstrip())
            if match:
                fields = match.groups()
                if PLACEHOLDER.fullmatch(fields[-1]):
                    errors.append(f"{location}: {fields[0]} has only a placeholder")
                yield location, fields
                break
        else:
            errors.append(f"{location}: malformed record")
    if fence:
        errors.append(f"{source}: unclosed code fence")


def inspect_plan(documents, handoff=False):
    errors, locations = [], {}
    requirements, checks, tasks = {}, {}, {}
    for source, text in documents:
        for location, fields in records(source, text, errors):
            key = fields[0]
            if key in locations:
                errors.append(f"{location}: duplicate {key}, first at {locations[key]}")
                continue
            locations[key] = location
            if key.startswith("R"):
                requirements[key] = fields[1]
            elif key.startswith("AC"):
                checks[key] = fields[1]
            else:
                linked = fields[1].replace(" ", "").split(",")
                deps = [] if fields[2] == "-" else fields[2].replace(" ", "").split(",")
                if len(set(linked + deps)) != len(linked + deps):
                    errors.append(f"{location}: {key} repeats a reference")
                tasks[key] = (linked, deps)

    def issue(key, reason):
        errors.append(f"{locations[key]}: {key} {reason}")

    coverage = {key: [] for key, scope in requirements.items() if scope == "must"}
    if not coverage:
        errors.append("no release requirements found")
    for check, req in checks.items():
        if req not in requirements:
            issue(check, f"references missing {req}")
        elif req not in coverage:
            issue(check, f"references deferred {req}")
        else:
            coverage[req].append(check)
    for req, linked in coverage.items():
        if not linked:
            issue(req, "has no acceptance check")

    assignments = {check: [] for check in checks}
    graph = TopologicalSorter()
    for task, (linked, deps) in tasks.items():
        for check in linked:
            if check in checks:
                assignments[check].append(task)
            else:
                issue(task, f"references missing {check}")
        for dep in deps:
            if dep not in tasks:
                issue(task, f"depends on missing {dep}")
        graph.add(task, *deps)
    if handoff or tasks:
        if not tasks:
            errors.append("handoff requires task records")
        for check, linked in assignments.items():
            if not linked:
                issue(check, "has no task")
    order = []
    try:
        order = list(graph.static_order())
    except CycleError as exc:
        errors.append("dependency cycle: " + " -> ".join(exc.args[1]))
    return {
        "ok": not errors,
        "counts": {"must": len(coverage), "later": len(requirements) - len(coverage),
                   "checks": len(checks), "tasks": len(tasks)},
        "coverage": coverage,
        "assignments": assignments,
        "order": [] if errors else order,
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--handoff", action="store_true", help="require complete task coverage")
    parser.add_argument("--json", action="store_true", help="emit a JSON report")
    args = parser.parse_args()
    try:
        docs = [(path, path.read_text(encoding="utf-8-sig")) for path in args.files]
    except (OSError, UnicodeError) as exc:
        if args.json:
            print(json.dumps({"ok": False, "errors": [str(exc)]}))
        else:
            print(exc, file=sys.stderr)
        return 2
    result = inspect_plan(docs, args.handoff)
    if args.json:
        print(json.dumps(result, indent=2))
    elif result["ok"]:
        print("Structure OK:", ", ".join(f"{k}={v}" for k, v in result["counts"].items()))
        if result["order"]:
            print("Dependency order:", ", ".join(result["order"]))
    else:
        for error in result["errors"]:
            print(error, file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
