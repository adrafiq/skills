---
name: obsidian-design
description: Synthesize research and constraints into a decision and an implementable design for one Obsidian project outcome. Use before writing agent tickets when responsibilities, interfaces, integration order or acceptance criteria need to be settled.
---

# Design one working slice

Read the project brief, relevant findings and experiments, existing decisions and applicable implementation contracts. Follow the vault's conventions. Resolve ambiguous project locations before writing. For discussion or a preview, return the design in chat.

## Establish what the evidence supports

1. State the user, trigger, expected result and agreed success criteria. Trace only the components that contribute to this result. Give independent outcomes their own future decisions.
2. Compare the viable options against the same constraints. Cite specific findings and link local experiments. Explain the choice, tradeoff, rejected alternatives and what evidence would change it. Preserve previous decisions and link superseding decisions.
3. Separate accepted constraints, proposed choices and unknowns. Give each blocking unknown a question or a small experiment with a decision rule. Identify which work can proceed independently. Where the implementation already exists, inspect its relevant entry points and consumers before proposing interface changes.

## Specify how the pieces work together

Create or update one design note in the project, using the existing architecture or decision template when available. Keep a simple change short. For a cross-component change include the following.

- **Outcome and decision** — the chosen slice, status, rationale, evidence links, constraints and scope boundaries. Record who accepted a choice when known. Treat a recommendation as proposed until accepted or covered by delegated authority.
- **End-to-end flow** — walk a representative input through each component to an observable result. State each component's responsibility, who owns each state transition, and the order of dependent actions.
- **Contracts** — identify the producer and consumer at each boundary. Give the inputs, outputs, required fields, units, invariants and error behavior. Link authoritative schemas or give a minimal concrete example for a new interface. Flag proposed paths and compatibility changes.
- **Failure and recovery** — follow a relevant failure through the same path. For side effects, explain what a retry, interruption or partial result means and how the system recovers.
- **Integration order** — name the first demonstrable path, independent work, fixtures that can stand in for missing dependencies, and the point where each real dependency must be verified.
- **Acceptance** — map the original outcome to test inputs, observable expectations and evidence. Cover both the successful path and the failure case. Label provisional thresholds and leave unmeasured results open.

## Check readiness

Trace the example across the proposed contracts. Verify that every required input has a source, every output has a consumer or user, and each failure has a defined outcome. Fix contradictions and check links. When editing a vault, link this note from the project or relevant findings so a new agent can follow the reasoning in both directions.

Return the design link or inline preview, the decisions it supports and the next step. Direct unresolved factual questions to `obsidian-research`. Give `obsidian-ticket` a bounded experiment or the settled work, including its dependencies, contract and acceptance criteria. Continue into ticket creation or implementation only if requested.
