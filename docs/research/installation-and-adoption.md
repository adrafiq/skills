# Installation and adoption research for the Obsidian workflow

This study covers the first workflow in [Adil Rafique’s skills collection](../../README.md). For current installation instructions and examples, see the [Obsidian workflow guide](../workflows/obsidian.md).

**Recommendation · 29 December 2026**

Lead with a project-scoped install from a hosted Git repository. Follow it immediately with a chat prompt that produces a useful result without requiring a configured vault. Keep the Python installer for downloaded archives. [Local experiment](#what-worked-with-our-package)

**Publication follow-up** — We published the [quickstart and example vault](https://github.com/adrafiq/skills/commit/03be4e88c19b50a4c9cfe0673a4fdf127f1cb573). In a clean project, the command below installed all five skills from GitHub. We compared both installed directory trees with the source, verified the bundled research fallback and ran the café replay from the downloaded GitHub ZIP. This verifies distribution. First-use testing with new users remains open.

```sh
npx skills add adrafiq/skills --skill 'obsidian-*' -a codex claude-code opencode --copy -y
```

## Which repositories were compared

I used GitHub’s **Most stars** view for the agent-skills topic and reviewed entries 2 through 7, the first consecutive group of directly relevant skill packages. The first entry focused on reverse engineering. I added a widely used workflow framework, a specification toolkit, the official Obsidian skills and the installer itself. The table is sorted by the rounded counts shown on the individual GitHub pages on 29 December 2026. It ranks this sample. Stars show popularity, while first-run success requires a separate usability test. [GitHub topic sorted by stars](https://github.com/topics/agent-skills?o=desc&s=stars)

| Repository | Stars | What the README does for a new user |
| --- | ---: | --- |
| [obra/superpowers](https://github.com/obra/superpowers) | 344.9k | Routes each client to its own install instructions and explains how the workflow starts. |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 221.0k | Uses a small before-and-after coding example, separate client commands and a deeper install guide. |
| [anthropics/skills](https://github.com/anthropics/skills) | 213.1k | Pairs marketplace instructions with a concrete request that uses the installed capability. |
| [github/spec-kit](https://github.com/github/spec-kit) | 157.4k | Walks through a project in order, distinguishing terminal setup from agent prompts. |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 146.2k | Offers an install request to paste into an agent and a demo review with the change and the result. Documents what setup changes. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134.6k | Starts with one named skill, shows example outputs and supplies an example prompt. |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 132.0k | Places a one-command install, reload instruction, first invocation and comparative visuals together. |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127.1k | Shows installation, preview with `--list` and targeted installation by task. |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 60.1k | Combines native plugin routes, a shared Skills CLI route and a manual copy option. |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 45.5k | Demonstrates discovery, installation, listing, checking for updates and removal. |

## What to borrow

| User question | Pattern to adopt | How it applies here |
| --- | --- | --- |
| Why would I use this? | Show the input and a real result. [gstack](https://github.com/garrytan/gstack) · [Impeccable](https://github.com/pbakaus/impeccable) | Put a short idea beside the first research question it generates. A small example can show the benefit without a recording. |
| How do I get it? | Give one main route and link alternatives. [Obsidian skills](https://github.com/obsidianmd/obsidian-skills) · [Addy Osmani’s skills](https://github.com/addyosmani/agent-skills) | Use the same repository for all three clients. Offer the Python ZIP route for people without Node. |
| Where do I type this? | Separate shell commands from agent prompts. [Spec Kit](https://github.com/github/spec-kit) · [Anthropic skills](https://github.com/anthropics/skills) | Label the two steps **In your terminal** and **In your agent**. Show the client-specific invocation on the second step. |
| Did it work? | Follow setup with a recognizable behavior check. [Superpowers OpenCode guide](https://github.com/obra/superpowers/blob/main/docs/README.opencode.md) · [Spec Kit installation](https://github.github.io/spec-kit/installation.html) | Check for the five names, then verify that framing returns a scoped problem and first question. |
| Can I try only a piece? | Offer one targeted skill and a concrete example. [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Start with framing alone. A user who only wants to structure an idea can stop there. |
| Can I undo it? | Document scope, updates, conflicts and removal together. [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [gstack uninstall](https://github.com/garrytan/gstack/blob/main/docs/uninstall.md) | Keep instructions specific to the original install method. Preserve the user's vault and separate research skill. |

## What worked with our package

The local repository was at `a057cfa` with no Git remote configured. At that revision the [README](https://github.com/adrafiq/skills/blob/a057cfa/README.md) introduced five skills and their interactions before the install command on line 20. The first prompt appeared on line 47 and assumed a Café project in the user's vault. The [Python installer](../../install.py) defaults to personal scope. Its `--project` flag selects a project directory. A project-scoped quickstart would narrow the first trial to one workspace.

I ran the locally cached Vercel Skills CLI **1.9.0** directly with Node, with telemetry disabled, from an empty temporary project. The equivalents below use `npx` for reproduction. Replace the filesystem path with the extracted repository location. The current upstream README specifies Node.js 22.20 or later. [CLI prerequisites](https://github.com/vercel-labs/skills) · [Command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills@1.9.0 add /path/to/obsidian-project-workflow --list
npx skills@1.9.0 add /path/to/obsidian-project-workflow --skill '*' -a codex claude-code opencode --copy -y
npx skills@1.9.0 list --json
```

| Check | Observed result |
| --- | --- |
| Discovery | Exactly five skills appeared. The bundled research instructions stayed inside the wrapper. |
| Project installation | The CLI created `.agents/skills`, `.claude/skills` and `skills-lock.json`. Codex and OpenCode shared the first directory. |
| Integrity | All ten installed skill folders matched the source files byte for byte, including both copies of `references/research.md`. |
| Client mapping | The CLI associated every skill with all three requested clients and also GitHub Copilot through shared discovery. This checks the installer’s mapping. Individual client sessions require a separate test. |

The experiment covered a local source and a clean project. Repository download, versioned installation, upgrades, rollback and first-time use by a new person remain untested. The shared directory means a client selection can still expose the skills to other compatible tools. [OpenCode discovery](https://opencode.ai/docs/skills/) · [Codex skill locations](https://developers.openai.com/codex/skills/)

## Draft quickstart for the README

**Turn a rough idea into a research question, then carry the evidence into a design and a ticket another agent can execute.**

### In your terminal

Run from the project where the skills should be available. The interactive route keeps user choices visible. The hosted test above used explicit client and copy flags. [Skills CLI source formats and options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills add adrafiq/skills
```

Choose your client and project scope. To inspect the available skills first, append `--list`. To start with one, append `--skill obsidian-frame`. For an extracted ZIP, run `python3 install.py all --project "/path/to/project"` from the package folder. The Python route uses the local files and checks existing copies for conflicts. [Python installer](../../install.py)

### In your agent

Open the project in your client. Start a fresh session if discovery needs a refresh. Use the appropriate prefix for the first prompt.

| Client | Start the prompt with |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$obsidian-frame` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/obsidian-frame` |
| [OpenCode V2](https://opencode.ai/docs/skills/) | `@obsidian-frame` or ask the agent to load the skill by name |

```text
$obsidian-frame My café has a long morning queue. I'm considering
preorders, shift changes and inventory tracking. Preview the brief in
chat. Give me one question to investigate first. Stop after framing.
```

**A useful result** identifies the queue to shorten, separates the three possible interventions and asks a measurable question such as “Would preorders reduce the cashier line while keeping pickup waits manageable?” The [framing skill](../../skills/obsidian-frame/SKILL.md) supports a chat preview. After that, a user can give the agent a writable vault folder and ask it to save the brief there.

### Carry one idea through the workflow

| Step | What the user should see |
| --- | --- |
| [Frame](../../skills/obsidian-frame/SKILL.md) | One outcome and the first question about queue times. |
| [Research](../../skills/obsidian-research/SKILL.md) | Evidence, remaining uncertainty and the local measurement needed. |
| [Design](../../skills/obsidian-design/SKILL.md) | A comparison with the same orders, fixed staffing, timing rules and a decision threshold. |
| [Ticket](../../skills/obsidian-ticket/SKILL.md) | A bounded experiment with fixtures, ownership and checks. Missing order data is visible as a blocker. |
| [Validate](../../skills/obsidian-validate/SKILL.md) | Once an agent has built the experiment, compare observed waits with the agreed criteria and link the results. |

## Adoption priorities

1. **Make the first result visible.** Move the example and its expected result next to the install instruction. Follow with a single optional vault-writing step. Explain where the new note appears.
2. **Test a published release.** Give the repo a stable URL and a versioned ZIP. Verify discovery, installation from that URL and the first prompt on each client. Test user and project scope separately. Keep the existing offline route.
3. **Cover return visits.** Document how users can list, update and remove these five skills with their original installer. For the CLI, test named operations on this package before publishing examples. For Python, explain identical copies, changed files and manual backup. [CLI management commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [Local installer](../../install.py)
4. **Test the documentation with new users.** Ask one person per client to use the README alone. Record time to first useful brief, where they hesitated, whether they could save the brief and whether a fresh session could find its next question. A small trial reveals friction. Larger adoption claims require a larger sample.

Revisit native marketplaces if people repeatedly struggle with their client's installation or discovery. The local CLI result supports trying the existing layout first.
