---
name: obsidian-ticket
description: Turn a settled project decision or a bounded research experiment into an agent ticket in Obsidian. Use when preparing an independent handoff with scoped ownership and verifiable acceptance checks.
---

# Prepare a ticket for a fresh session

Read the project outcome, relevant requirement, latest decision, design note from `obsidian-design` or equivalent contracts, research evidence and applicable repository instructions. Use the requested vault and implementation repo. Resolve uncertain locations before editing. For a preview, return the ticket in chat.

## Decide what is ready

- Identify the smallest independently reviewable change with a testable result. For a larger request, split by outcomes and state the order, shared contracts and ownership conflicts.
- Trace the assigned work to the design's input, output, failure behavior and acceptance criteria. If a required interface or architectural choice is missing, name the decision for `obsidian-design`. When a measurement can settle it, prepare an experiment ticket with a decision rule. Keep dependent implementation work blocked.
- Inspect the actual repo for current paths, entry points and verification commands. Mark new paths and proposed commands explicitly. If creating the command is part of the work, include that step and how to verify it. Record absent access, unknown revisions or missing prerequisites where they affect execution.

## Write the handoff

Match the vault's ticket template, ID sequence and status vocabulary. Reuse an existing ticket for the same work. Otherwise use a descriptive note with a stable ID and these fields or equivalent sections.

- **Outcome** — user-visible behavior, scope, exclusions and why it matters.
- **Read first** — link the source requirement, accepted decision, research findings and contract in reading order. Summarize the essential constraints so the ticket makes sense without chat history.
- **Start conditions** — implementation repo and baseline revision when available, environment, prerequisite tickets and evidence, test fixtures and permitted side effects.
- **Ownership and changes** — paths or modules, integration points, data and error behavior, ordered work and boundaries with concurrent tickets.
- **Acceptance** — concrete inputs, expected outcomes, relevant failure or retry cases, exact checks, and where to put evidence. Include a check of the consumer or integrated path when a boundary changes.
- **Return** — changed files and revision, commands with observed results, links to evidence, remaining risks and any decision that needs revisiting.

## Check the handoff

Read the ticket as a new agent with only the named files and links. Verify targets and dependency direction. Could the agent locate the work, understand the constraints, execute the checks and recognize completion? Fill gaps from available evidence. Mark it ready only when essential inputs are available, otherwise name the blocker. Update the project index if used. Return the ticket link and readiness. Continue to dispatch or implementation only when the user has requested it.
