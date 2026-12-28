[All workflows](../../README.md#workflows)

# Obsidian Project Workflow

Turn a rough idea into a decision, a ticket another agent can pick up, and evidence that the result works. Five skills keep the reasoning in linked Markdown notes across Codex, Claude Code and OpenCode sessions.

> **Idea** — “Our café has a long morning line. Should we try preorders, change shifts or track inventory?”
>
> **First question** — “Would preorders reduce the cashier line without increasing pickup waits?”

[Explore the example vault](../../examples/cafe) · [See the measured result](../../examples/cafe/05%20Evidence.md) · [Install from a ZIP](#offline-install)

## Quick start

### 1. In your terminal

Open the project folder where you want to use the skills. With [Node.js 22.20+ and the Skills CLI](https://github.com/vercel-labs/skills), run this command and choose your client and project scope when prompted.

```sh
npx skills add adrafiq/skills --skill 'obsidian-*'
```

To try just the first skill, replace `'obsidian-*'` with `obsidian-frame`. To install the workflow for Codex, Claude Code and OpenCode in this project in one step, run the following.

```sh
npx skills add adrafiq/skills --skill 'obsidian-*' -a codex claude-code opencode --copy -y
```

### 2. In your agent

Start a fresh chat in the same project. Try this prompt in Codex, or replace the first word using the table below. The preview works before you set up a vault.

```text
$obsidian-frame My café has a long morning line. I'm considering
preorders, shift changes and inventory tracking. Preview a brief in chat.
Separate the ideas and give me one question to investigate first.
```

| Client | Start the prompt with |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$obsidian-frame` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/obsidian-frame` |
| [OpenCode V2](https://opencode.ai/docs/skills/) | `@obsidian-frame` or ask your agent to load `obsidian-frame` by name |

**You should see** a proposed outcome, a breakdown of the ideas and one question you can test. Compare it with the [example brief](../../examples/cafe/01%20Brief.md). When you're ready to save, tell the agent which writable vault folder to use. Give it the code repository path too if the two live separately. The skills work directly with Markdown files.

## What happens next?

The decision owner accepts a proposal. An agent can record that choice in the vault or make it within authority the owner has explicitly delegated.

| Where you are | What to do next |
| --- | --- |
| The recommendation is ready to accept | Tell the agent in plain language, “I accept option B for the pilot. Record who decided, when, why and which evidence supports it.” Use `obsidian-design` to work out any remaining interfaces, then `obsidian-ticket` for implementation. |
| A measurement could change the decision | Keep the proposal open. Use `obsidian-ticket` to specify the smallest experiment, its inputs and which result would favor each option. |
| The experiment is ready to run | If the test exists, ask `obsidian-validate` to run it and record the results. If it needs building, give the ticket to your coding agent first. |
| The results are in | Compare them with the agreed decision rule. The owner can accept or reject the proposal, or request a specific follow-up if the evidence is inconclusive. Link the outcome to the evidence note. |

For example, try this with the [café experiment ticket](../../examples/cafe/04%20Ticket.md) in a local copy of this repository.

```text
$obsidian-validate Run CAF-01 using examples/cafe/replay.py.
Compare both queues and on-site p90 with the decision rule in 03 Design.
Show me the results in chat and leave the pilot decision open.
```

## Follow a project from idea to evidence

Open [examples/cafe](../../examples/cafe) as a vault in Obsidian and select **Project Story.canvas**. Each card links to a working note. On GitHub, use the links below.

```mermaid
flowchart LR
    A[Frame] --> B[Research] --> C[Design] --> D[Ticket]
    D --> E[Build or run] --> F[Validate]
    F -. New question .-> B
```

| Skill | What to ask next | Example output |
| --- | --- | --- |
| [obsidian-frame](../../skills/obsidian-frame/SKILL.md) | Which parts of this idea belong together? | [A measurable outcome](../../examples/cafe/01%20Brief.md) |
| [obsidian-research](../../skills/obsidian-research/SKILL.md) | What can we establish from sources and what needs a local measurement? | [A question about two queues](../../examples/cafe/02%20Research.md) |
| [obsidian-design](../../skills/obsidian-design/SKILL.md) | How do we compare both scenarios using the same orders? | [Inputs, ordering rules and decision criteria](../../examples/cafe/03%20Design.md) |
| [obsidian-ticket](../../skills/obsidian-ticket/SKILL.md) | Give a fresh agent the experiment and its acceptance checks. | [An executable handoff](../../examples/cafe/04%20Ticket.md) |
| [obsidian-validate](../../skills/obsidian-validate/SKILL.md) | Run the experiment and compare the outcome to the agreed criteria. | [Observed timings and limits](../../examples/cafe/05%20Evidence.md) |

The implementation agent builds from the ticket using your normal coding workflow. This example includes the [completed replay](../../examples/cafe/replay.py). To reproduce it, download the [repository ZIP](https://github.com/adrafiq/skills/archive/refs/heads/main.zip) or clone the repo. Run this from its root with Python 3.9+.

```sh
python3 examples/cafe/replay.py
```

With four synthetic orders, the slowest customer's time on site falls from **120 to 95 seconds**. The evidence note explains what still needs testing in a busy café.

## Offline install

The [Python installer](../../install.py) packages the five Obsidian skills. Its `all` option selects all three clients.

Extract the [ZIP](https://github.com/adrafiq/skills/archive/refs/heads/main.zip), open a terminal in the folder containing `install.py`, and use Python 3.9+. This route uses the standard library and copies files to personal skill folders by default.

| Target | Command | Personal destination |
| --- | --- | --- |
| All three | `python3 install.py all` | All paths below |
| Codex | `python3 install.py codex` | `~/.agents/skills/` |
| Claude Code | `python3 install.py claude` | `~/.claude/skills/` |
| OpenCode | `python3 install.py opencode` | `~/.config/opencode/skills/` |

Append `--dry-run` to preview changes or `--project "/path/to/project"` for an existing project. That uses `.agents/skills/`, `.claude/skills/` and `.opencode/skills/` under the chosen directory. OpenCode also discovers shared locations.

## Verify, update and remove

Use the same installation method and scope for maintenance.

- **Skills CLI** — Run `npx skills list` in the project. Look for the names you selected from the table above. Check for updates with `npx skills check`. To update or remove one skill, use `npx skills update obsidian-frame` or `npx skills remove obsidian-frame` and substitute the installed name. For personal installations, include `-g`. [CLI command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
- **Python installer** — Repeat the install command with `--dry-run`. Identical copies are reported as installed. To upgrade a changed folder, compare it with the new release and move the old copy outside the skills directory before reinstalling. To uninstall, remove only the five named skill folders from the selected destinations.
- **Missing skills** — Confirm the project path and scope, then reopen the client. If you see duplicate entries, check for both personal and project copies before removing any.
- **Research** — `obsidian-research` reuses the installed `research` skill or reads the [bundled fallback](../../skills/obsidian-research/references/research.md). It uses a background researcher where supported and reports when it has to research directly. The fallback stays inside the wrapper.

[Read the installation and adoption research](../research/installation-and-adoption.md)
