# Testing PRD Architect

## Run the checks

From the repository root, use Python 3.10 or newer.

```sh
python -B -m unittest discover -s tests -v
python tools/build.py --check
python tools/install.py shared claude --dry-run
python skills/prd-architect/scripts/check_trace.py skills/prd-architect/references/example.md --handoff
```

The [worked example](../skills/prd-architect/references/example.md) should report two release requirements, one deferred idea, four acceptance checks, and two tasks in dependency order, T1 followed by T2.

The tests cover cross-file references, branching dependencies, duplicate IDs, deferred work, broken links, cycles, fenced code, empty templates, malformed input, and read-only validation. Distribution tests check the ZIP contents, license, standalone guide, five project installation targets, custom destinations, repeat installations, and conflicts with local edits.

For Codex validation, run the system skill creator's `quick_validate.py` against `skills/prd-architect`. That external validator uses PyYAML. The packaged checker and installer use only the Python standard library.

## Portability checks

These results describe separate checks of file installation, client discovery, and assistant behavior. They do not establish that every client automatically selects the skill or that different models produce identical output.

| Check | Observed result |
| --- | --- |
| Standard package | The Agent Skills reference validator and Codex validator accepted the skill. The ZIP was extracted to a separate folder, its links were checked, and the checker ran against the packaged example. |
| Claude Code 2.1.347 | Local initialization returned the `prd-architect` command and its description without a model request. |
| OpenCode 2.5.1 | OpenCode listed the skill and read `SKILL.md` from the shared user directory. The initial list was empty while discovery was still running. |
| skills CLI 1.12.2 | Specifying all 78 [CLI targets](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md) produced 21 distinct installation paths. The files matched after normalizing YAML formatting and surrounding whitespace. Wildcard selection skipped some targets when their project folders were missing. |
| Short prompt | A chat simulation without tools identified conflicting order cancellation rules, a dependency cycle between two tasks, and a missing check for cancellation before shipment. |
| Standalone guide | An English chat simulation produced a room booking PRD. It covered concurrent requests, kept calendar integration out of scope, and checked task links manually. |

The CLI tests used temporary projects, simulated target directories, `--project --copy`, and disabled telemetry. The count of 78 refers to installer targets. The tests did not run 78 models, upload the package to cloud accounts, or exercise every editor interface.

## Behavioral scenarios

Three independent trials used the local skill folder. Each trial received a brief, the skill location, and output constraints. Reviewers inspected the text responses manually. Repeat these scenarios when changing the instructions.

| Scenario | Brief | Observed result |
| --- | --- | --- |
| Merge two drafts | Approved draft A allows all members to upload up to 5 MB. Draft B proposes a 10 MB limit for supervisors only. Both use R1 and R2 and require previews. B defers compression. | The response kept A as the approved rule, recorded B as an alternative, mapped the original IDs, combined the preview requirements, and excluded compression. It suggested tests at the exact size limits. |
| Review without code access | Report links always work without signing in, access must end immediately when membership is revoked, and a PDF task conflicts with the release scope. | The response identified the access conflict as a blocker and proposed tests before and after revocation. It flagged the PDF task, a missing sharing check, and an incomplete metric. |
| Define an AI feature | Only the assigned agent may view a shift handoff summary. Refund status must be accurate. No evaluation data is available. | The draft distinguished a refund request from approval and payment. It covered misleading messages, conflicting evidence, and revoked access. It left sample size and pass thresholds open. |

## After changing the skill

- Repeat the scenarios above and compare the decisions, even when the wording varies.
- Check that the skill description leaves ordinary bug fixes and pull request reviews outside its scope.
- Compare installed files with the intended revision. Run the packaged example from a different working directory to catch hidden path dependencies.
- Check explicit invocation separately from automatic selection. File and metadata checks alone cannot confirm that an active client has reloaded its skill catalog.
