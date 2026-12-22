# Delivery planning

Read the selected PRD revision, decisions and any existing plan. Distinguish a proposed breakdown from an approved commitment. Keep the output in the requested format.

1. Build a coverage map from release requirements to acceptance checks. Where a check is missing, propose it and label it. Separate deferred requirements and unresolved alternatives.
2. Split the work into small user-observable changes. An enabling task should identify its dependent behavior and how to verify it. Include the minimum context a new engineer needs, the boundary of the change, linked checks and the expected evidence.
3. Order by actual prerequisites. Mark independent work, missing decisions, and anything waiting on another system. Avoid cycles and artificial ordering. A task with an unresolved prerequisite stays blocked even if its own text is complete.
4. Reconcile the plan in both directions. Every release check should have an owner task, every task should serve an in-scope check, and no deferred capability should slip in. Give focused QA scenarios including a realistic failure.
5. If a technical spec is requested, add observed integration points, proposed contract changes, migration or compatibility effects, and verification methods separately. Do not invent files or endpoints. If a machine format is requested, read its actual schema or state the compatibility gap.

For a compact Markdown list, see [trace checks](trace.md). A richer task can add nested bullets for scope, dependencies, verification and stop conditions. For a blocked task, name the missing decision in the text and exclude it and its dependents from the actionable list.

For an autonomous executor, provide one bounded task at a time with inputs, permitted scope, completion evidence and conditions to stop. Leave statuses pending until results are observed. A plan itself starts no agents, writes no external tickets and runs no deployment.
