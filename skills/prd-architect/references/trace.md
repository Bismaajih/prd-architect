# Optional trace check

Use this syntax for the compact format only. Preserve other schemas and inspect their links manually. See [a complete example](example.md).

Use one plain Markdown bullet per record, starting at the left margin. IDs use positive integers without leading zeroes. Replace bracketed template descriptions with actual text. Records consisting solely of a bracketed placeholder, TODO or TBD fail the check. Place explanatory prose outside the record prefix.

```text
- R1 [must] Release obligation
- R2 [later] Deferred idea
- AC1 [R1] Setup, action and expected result
- AC2 [R1] Failure case and observable recovery
- T1 [AC1] [after=-] First change
- T2 [AC2] [after=T1] Follow-up
```

A check belongs to one release requirement. A task can cover several checks, e.g. `[AC1,AC2]`, and can depend on several tasks, e.g. `[after=T1,T2]`. Use `[after=-]` for independent work. Exclude deferred items from acceptance and tasks. Keep examples of the syntax in fenced code blocks.

## Manual check

List every release ID and its linked checks. For a handoff, list the tasks covering each check. Read the task references back to the original obligations. Flag duplicate IDs, unknown references, release gaps and deferred items that reappear. To check dependency order, repeatedly select tasks with all prerequisites already listed. If work remains with no selectable task, look for a missing prerequisite or cycle. Report unresolved decisions separately even when the order is valid.

## Optional local checker

Run from the skill directory with Python 3.10+ and absolute input paths if needed. Resolve the script relative to the installed skill, not the project. It reads UTF-8 files without changing them.

```sh
python scripts/check_trace.py /path/to/prd.md
python scripts/check_trace.py /path/to/prd.md /path/to/tasks.md --handoff
python scripts/check_trace.py references/example.md --handoff --json
```

Combine files for a **single** plan with unique IDs. Require complete task coverage with `--handoff`. Including task records also enables that check. Exit codes are 0 for structurally connected, 1 for invalid links or record syntax, 2 for usage or input errors. JSON reports counts, coverage, dependency order and diagnostics.

This is a narrow list parser. It skips ordinary prose, tables and fenced code. It cannot validate meaning, evidence, permission to start, pending product decisions, or actual test results. Dependency order includes blocked tasks. Check their text before recommending a next step.
