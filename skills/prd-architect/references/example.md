# Sample PRD and delivery plan

This fictional example uses the access rules and data from a simulated brief.

## Exporting a support queue

**Draft.** Shift coordinators copy ticket IDs one at a time when handing work over to the next shift. They need a list of open tickets that match the active filters. According to the brief, support agents can view the queue but cannot export it.

**Desired outcome.** Reduce the time between selecting filters and preparing the handoff list. Compare the median time per handoff before and during a pilot using observer notes. The team still needs to agree on the baseline, target, and observation period.

**Release scope.** Export one queue at a time. Include matches from every page. Exclude ticket text, internal notes, and requester information.

- R1 [must] Coordinators can download a CSV with one column, `ticket_id`. Include each open ticket that matches the filters at the time of the request exactly once. If nothing matches, show a message without creating a file.
- R2 [must] Recheck the user's role when they request the file. Deny access to anyone who is not a coordinator without sending ticket data.
- R3 [later] Email the export automatically at the end of each shift.

## Acceptance criteria

- AC1 [R1] Open tickets A and B match the filter on separate pages. C is closed and D falls outside the filter. The coordinator's CSV contains only the `ticket_id` header and one row each for A and B.
- AC2 [R1] When the filter matches no open tickets, the coordinator sees “No tickets found” and receives no download.
- AC3 [R2] An agent requesting the file directly receives an access denial and no ticket data.
- AC4 [R2] A coordinator who loses that role after opening the queue but before requesting the file receives the same denial.

**Risk.** Changes to the queue can move a ticket between pages during an export. Test that case and verify that its ID appears only once. Decide on an export size limit before a wider rollout.

## Proposed delivery plan

- T1 [AC3,AC4] [after=-] Check permissions at export time and demonstrate that neither denial path returns ticket data.
- T2 [AC1,AC2] [after=T1] Add the coordinator export and verify the CSV across pages and the message for an empty result.

This draft awaits approval. Implementation and product testing have not started.
