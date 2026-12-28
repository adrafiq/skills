---
name: obsidian-research
description: Research one decision for an Obsidian project using the research skill. Use when a component question needs primary evidence, tradeoffs and a decision or a bounded experiment in the vault.
---

# Research one decision

Start with the requested question or the next unresolved question in the project brief. Identify the affected outcome, the alternatives and the evidence that could change the decision. If the user asks for several topics, handle independent questions in separate turns or notes as requested.

## Reuse the research skill

1. Load and follow the installed skill named exactly `research` (`$research` in Codex). Use the host's skill loader or read the discovered skill file. If it is unavailable, read and follow [the supplied research skill](references/research.md) relative to this skill directory. Use one copy. Keep delegation to one level by assigning the underlying research task directly to the researcher.
2. Choose the single findings note before dispatch. Follow the project's research folder and template. Reuse the existing note for the same question. For a new project use a descriptive Markdown filename inside the selected project folder. If the vault is separate from the repo, specify the authorized project note as the destination. If the request is for discussion only, have the researcher return Markdown in memory.
3. Give the background researcher the precise question, constraints, versions if known, source requirements and destination. Establish one writer for the findings. While it reads, inspect local interfaces, previous decisions and affected work. Where background agents are unavailable, disclose that limitation and perform the same research directly.
4. Wait for the findings. Check that each material external claim has a primary source that supports it. Record retrieval date, applicable version, gaps and contradictions. Distinguish documented capabilities from local observations and your own recommendations. Mark missing evidence as unresolved.

## Close the turn

In the same findings note, compare viable options against the original outcome and constraints. State the recommendation, tradeoff, status and what it unlocks. Preserve earlier decisions and mark proposals as proposed until accepted by the decision owner or covered by delegated authority.

When measurement could change the choice, specify the smallest decisive experiment, including input, environment, observable result, failure threshold and how each result affects the choice. Run it only within the requested scope. Report actual results separately.

Link the note back to the question and any existing decision or work it affects. Update the queue link and status when maintaining the vault. For `obsidian-design`, identify the outcome, supported choices, constraints, affected interfaces and unresolved questions. If the choice depends on measurement, give `obsidian-ticket` the experiment and decision rule. Return the finding, confidence limits and next decision. Keep the research turn bounded to this question.
