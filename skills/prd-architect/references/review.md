# Review, revise and reconcile

## Review

Anchor the review to the supplied revision and any referenced decisions. State whether the code, tests, analytics or supporting material were available. Use the document's own labels. Review sparse notes as sparse notes.

1. **Walk the user's journey.** Can the intended actor reach the promised outcome? Try the most relevant counterexample, such as a revoked permission between starting and finishing a request. Look for an inaccessible state, duplicate effect, lost data or unclear recovery.
2. **Check evidence.** Separate current behavior, proposed behavior and unsupported claims. Compare contract details with actual sources when accessible. A difference between today's code and a future requirement can be intentional. Report stale descriptions of today separately.
3. **Trace both ways.** Connect the stated problem to its release scope, each obligation to an observable check, and planned tasks back to checks. Identify uncovered obligations, orphan work, conflicting priorities, contradictory examples and exclusions that quietly return. Check diagrams and tables against the text.
4. **Challenge the decision.** Pick an assumption whose failure would change the plan. Describe a plausible counterexample and the cheapest discriminating check. Distinguish a measurement gap from an implementation blocker.
5. **Report** findings in order of consequence. Give the location or ID, concrete evidence, user impact, proposed correction and how to verify it. Use *blocker* for a decision that prevents safe or unambiguous delivery, *major* for likely rework or a missed outcome, and *minor* for a limited clarification. Skip empty categories. If no material defect is supported, say what was checked and what remains unverified.

A review can recommend readiness. It cannot grant stakeholder approval. Avoid numerical quality scores unless a rubric was supplied or requested.

## Revise or merge

- Identify the source of truth for each disputed topic. Explicit user decisions govern the requested draft. A more recent date alone does not establish authority.
- Align terms, actors, units and scope before comparing text. Separate duplicate requirements from similar ones with different permission sets, thresholds or error behavior.
- Preserve unaffected wording and stable IDs. When IDs collide across documents, qualify them by source and include a map from old IDs to canonical ones. Keep distinct requirements distinct. Mark retired IDs instead of recycling them.
- Resolve conflicts only with evidence. Otherwise give both alternatives, their consequences, and the affected checks or tasks. Keep disputed work conditional. Continue with unaffected parts.
- Propagate the decision to examples, metrics, tests, dependencies and release scope. Summarize the changes and record unresolved conflicts. Do not silently carry approval from an older version to a materially changed draft.

Example: A allows exports for everyone while B restricts them to owners. Keep the shared file format. Mark non-owner behavior unresolved and show how each policy changes the denial test. Do not assume a union or intersection of permissions.
