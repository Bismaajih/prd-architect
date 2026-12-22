# From a request to a decision

## Size the discussion

Start with the decision the reader must make. If the input already explains the problem, audience, constraints and acceptable result, draft immediately. For an ambiguous request, ask about the unknown that would most change the result. Offer concrete options and their implications when that makes the choice easier.

- **One small change** — describe the affected person, current friction, proposed behavior, explicit limit and observable checks. A few paragraphs can suffice.
- **One feature** — use the team's template or [the outline](../assets/prd.md). Keep detailed design open unless a choice is a product constraint.
- **Several capabilities** — map journeys to capabilities, owners if known, interactions and shared rules. Give each capability one home for its requirements. Reference those IDs across journeys.
- **Several initiatives** — state the common outcome, sequence, rollout boundaries and incompatible assumptions. Detail each initiative only to the requested depth.
- **Workshop** — use the agreed outline. Present one section with evidence and remaining decisions, then let the user revise or accept it before moving on. Carry accepted decisions forward. Reopen a settled point only when new information changes it.

## Ground the scope

Identify who is trying to accomplish what, the trigger, the current alternative and what fails today. Separate a proposed solution from the outcome. If the only evidence is the request, say so. For an untested premise, suggest a cheap observation or prototype and describe which result would change the decision.

For existing products, follow one representative flow from entry point to visible outcome. Compare current behavior with requested behavior, including access boundaries, saved data, older clients and failure recovery where relevant. Record the basis for each claim. An unavailable repository leaves current behavior unverified. A new product can begin directly with a proposed journey.

Trace the smallest useful release end to end. For each candidate requirement, describe what breaks if it is removed. Defer optional work explicitly. Show meaningful transitions such as empty, pending, denied, partial, retried and recovered. Pick those the actual feature can encounter.

## Make success observable

- Give a requirement a stable ID, actor or context, trigger and visible result. Include units, limits and applicable permissions when they change the verdict. Separate independent obligations.
- Derive checks from concrete examples. For each check, provide the initial state, action and expected observation, including what must remain unchanged on failure. Use the relevant surface, such as a device, an API response or a saved file.
- Separate release acceptance from longer-term product outcomes. For a metric, specify the population, event or calculation, time window, data source and possible harmful trade-off. Label missing baselines or target decisions. Suggest how to measure them. Never turn proposed thresholds into observed numbers.
- For variable model behavior, separate mechanical constraints from quality judgments. Describe representative inputs, expected behavior, forbidden outcomes, abstention and review criteria. Specify or flag the sample, repetitions, aggregation and pass rule before evaluation. Include misleading source content and unavailable evidence where relevant. Do not claim a run happened from a plan alone.
- For a consequential dependency, describe what happens if it is unavailable and which requirement becomes blocked. Distinguish a release blocker from an unanswered design detail.
