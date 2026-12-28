# Obsidian Project Workflow

Four portable agent skills keep a project understandable across sessions. Start with a user outcome, explore one decision at a time, and give a fresh agent enough context to carry out and verify the work.

| Skill | Use it to | What it leaves in the vault |
| --- | --- | --- |
| [obsidian-frame](skills/obsidian-frame/SKILL.md) | Decide which parts of a large idea belong together | A scoped brief, component map and first research question |
| [obsidian-research](skills/obsidian-research/SKILL.md) | Investigate one question with primary sources | A cited recommendation or a decisive experiment |
| [obsidian-ticket](skills/obsidian-ticket/SKILL.md) | Prepare a handoff for another agent | An implementation or experiment ticket with dependencies and acceptance checks |
| [obsidian-validate](skills/obsidian-validate/SKILL.md) | Exercise a working slice against the original outcome | Observed results, limitations and the next decision |

Invoke each skill individually. The implementation agent works from the ticket using your usual coding workflow. A failed validation can send you back to research.

## Install

From the repository root, run one command with Python 3.9 or later. The installer uses the standard library and local files.

```sh
python3 install.py all
```

For one client, choose the corresponding command.

| Client | Command | Personal destination | Invoke |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `python3 install.py codex` | `~/.agents/skills/` | `$obsidian-frame` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 install.py claude` | `~/.claude/skills/` | `/obsidian-frame` |
| [OpenCode](https://opencode.ai/docs/skills/) | `python3 install.py opencode` | `~/.config/opencode/skills/` | `@obsidian-frame` on V2, or ask the agent to load the skill by name |

For a project-only install, pass an existing project root. You can preview either mode with `--dry-run`.

```sh
python3 install.py all --dry-run
python3 install.py all --project "/path/to/project"
```

Project destinations are `.agents/skills/`, `.claude/skills/` and `.opencode/skills/` respectively. OpenCode can also discover the Codex and Claude directories. The `all` command puts the same four skills in each native location. Use one scope for a given project to avoid competing copies.

The installer checks for conflicts before copying. Identical copies are skipped. If a folder differs, compare it with the package and move the old copy outside the skill directory before reinstalling. A retry reuses completed copies. To uninstall, remove only the four named folders you installed. Your vault and the separate `research` skill are independent of these copies.

## First run

Open a session with access to the project notes and, when relevant, its code repository. Supply paths if those locations are separate. Reopen the client if discovery needs a refresh. The examples below use Codex syntax. Substitute the invocation form for your client.

```text
$obsidian-frame Our ideas include pickup orders, staffing and inventory.
We want to shorten the morning queue. Frame the first outcome in the Café
project in my vault and identify the first question. Stop after framing.

$obsidian-research In the Café project, investigate whether preordering
reduces the time to pickup or moves the queue to fulfillment. Record what
we can establish from primary sources and what needs a local measurement.

$obsidian-ticket Prepare one experiment ticket from that research note.
Use the synthetic orders in the project repo and specify a comparison
against the current pickup process.

$obsidian-validate Run the completed experiment in the project repo.
Compare the observed wait times with the ticket's agreed criteria and link
the evidence back to the Café project.
```

For discussion, ask for a preview in chat. For vault work, the skills follow existing note names, templates and links. They can work directly on Markdown files without an Obsidian plugin.

## How research works

`obsidian-research` loads the existing `research` skill by name, delegates primary-source research, and adds the project decision and experiment to the same findings note. A [bundled copy of the supplied instructions](skills/obsidian-research/references/research.md) provides the fallback when that skill is absent. Only the four `obsidian-*` skills are registered. When a host lacks background agents, the wrapper reports the limitation and performs the research directly.
