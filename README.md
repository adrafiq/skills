# Adil Rafique’s agent skills

I keep the skills I use across my workflows here. Each skill handles one task. You can install it on its own or choose a workflow to see how the skills work together in Codex, Claude Code and OpenCode.

## Workflows

| Workflow | What you can do | Try it |
| --- | --- | --- |
| [Obsidian project workflow](docs/workflows/obsidian.md) | Turn an idea into a research question, a design, an agent ticket and a record of what passed validation. | [First prompt](docs/workflows/obsidian.md#2-in-your-agent) · [Example vault](examples/cafe) |

## Install

Run these commands from your project directory with [Node.js 22.20+ and the Skills CLI](https://github.com/vercel-labs/skills). Choose the option that fits how much you want to install.

**Browse the collection** before installing anything.

```sh
npx skills add adrafiq/skills --list
```

**Install one skill** by its name. For example, `obsidian-frame` helps you scope an idea.

```sh
npx skills add adrafiq/skills --skill obsidian-frame
```

**Install a workflow** by its prefix. This example selects the Obsidian skills.

```sh
npx skills add adrafiq/skills --skill 'obsidian-*'
```

Choose your client and scope when prompted. Use `-g` for a personal installation across projects. For an offline install, see the [Obsidian ZIP instructions](docs/workflows/obsidian.md#offline-install).

## First run

Start a chat in the same project. For the Obsidian example, try this in Codex.

```text
$obsidian-frame I want to shorten the morning line at my café.
I'm considering preorders, shift changes and inventory tracking.
Preview a brief in chat and give me one question to investigate first.
```

In Claude Code, start with `/obsidian-frame`. In OpenCode V2, use `@obsidian-frame`. You can try the preview before setting up a vault. [Compare your result with the example brief](examples/cafe/01%20Brief.md).

## Find a skill

- [Skill definitions](skills/) live in `skills/<workflow>-<action>/SKILL.md`. The folder name is the installable skill name.
- [Workflow guides](docs/workflows/) explain when to use each skill, how the steps connect and what a successful result looks like.
- [Examples](examples/) show the inputs, working files and results for a specific use case.

## Verify, update and remove

Run `npx skills list` to see what’s installed and `npx skills check` to check for updates. To manage one skill, use `npx skills update obsidian-frame` or `npx skills remove obsidian-frame`, substituting its name. Use the same scope as the original install. [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
