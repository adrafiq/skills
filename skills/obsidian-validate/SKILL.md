---
name: obsidian-validate
description: Validate a working project slice against its original user outcome and record evidence in Obsidian. Use for integration checks, acceptance reviews and decisions about what to build or investigate next.
---

# Validate a working slice

Start from the original user outcome and the claimed change. Read the relevant tickets, decisions, acceptance criteria, previous evidence and repository instructions. Identify the exact revision or local state and the environment available. For a plan-only request, describe the checks and stop before running them.

## Exercise the outcome

1. Map each acceptance claim to an observable result and an existing check, fixture or user journey. Keep agreed thresholds fixed. If success criteria are missing, label any proposed criteria and report measurements separately.
2. Run the focused checks and then the smallest meaningful integrated path through the normal entry point. Verify the actual output or resulting state. Include a relevant failure case at the boundary most likely to invalidate the claim, such as a stale input or interrupted handoff.
3. Use the environment and side effects authorized for this task. If a live check is unavailable, run a safe local substitute where useful and report exactly what remains untested. Distinguish fixture, staging and production evidence.
4. Compare expectations and observations for each claim. Use **pass**, **fail**, **blocked** or **untested** and give the reason. A passing component test establishes only that component's behavior. Identify the first failing boundary and a reproducible example when possible.

## Record the evidence

Use the vault's evidence template and link back to the outcome, tickets and decisions. In a new vault, use one dated evidence note per distinct run. Include revision or working-tree state, environment and versions, fixture or sample, commands, expected and actual results, sanitized artifact references, limitations and reviewer if required. Preserve past runs. For chat-only requests, return this record inline.

State whether the original outcome was demonstrated in the tested environment. Leave any release that requires additional evidence or approval pending. Update applicable evidence links and statuses within the requested scope. Recommend one next action based on the result. Route missing evidence to `obsidian-research`, an invalidated design or incompatible contract to `obsidian-design`, and a specific implementation fix or follow-up to `obsidian-ticket`.
