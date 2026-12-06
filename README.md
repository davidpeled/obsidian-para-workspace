# obsidian-para-workspace

[![CI](https://github.com/davidpeled/obsidian-para-workspace/actions/workflows/ci.yml/badge.svg)](https://github.com/davidpeled/obsidian-para-workspace/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A work-ready Obsidian vault template using the [PARA method](https://fortelabs.com/blog/para/), with AI agents that file your notes, prepare meetings and track projects. It supports **Claude Code**, **GitHub Copilot**, and **OpenAI Codex**. The shared rules in `AGENTS.md` also work with other agents.

## Quick start

1. Click **Use this template** on GitHub (keep your copy **private**, since it will hold work notes), or clone it:
   ```bash
   git clone https://github.com/davidpeled/obsidian-para-workspace.git my-vault
   ```
2. Open the folder in Obsidian (**Open folder as vault**). The core plugins **Templates** and **Daily notes** are pre-configured in `.obsidian/`.
3. Drop anything new into `00 Inbox/`. Don't organize while capturing.
4. Run your AI agent from the vault root and ask it to process the inbox:
   - **Claude Code:** `/triage`
   - **GitHub Copilot (VS Code agent mode):** `/triage`, or pick the `para-router` agent
   - **Codex:** `$para-router` or “Process the inbox using the para-router skill.”
   - **Any other agent:** "process the inbox per AGENTS.md"
5. Delete or rename the `_Example` folders once you have real projects, areas and resources.

## Structure

| Folder | What goes here | Test |
|---|---|---|
| `00 Inbox/` | Raw captures, unsorted | "I haven't decided yet" |
| `01 Projects/` | Short-term efforts with a goal and an end date | "Can it be *finished*?" |
| `02 Areas/` | Ongoing responsibilities you maintain | "Is it a standard I keep up, with no end?" |
| `03 Resources/` | Reference material and topics of interest | "Might this be useful later?" |
| `04 Archives/` | Inactive items from the other three | "Done, dropped or no longer relevant?" |
| `05 Daily/` | Daily notes / work log | Date-based journal |
| `99 System/` | Templates, attachments, vault plumbing | Not content |

Each project, area and resource gets **its own folder** with an index note of the same name (e.g. `01 Projects/Q1 Pricing Revamp/Q1 Pricing Revamp.md`).

### Work folders
### Work folders

| Folder | PARA bucket | Purpose |
|---|---|---|
| `01 Projects/<Project>/` | Project | Scaffolded from `99 System/Templates/Project/`: index with status/health, `Status Log`, `Schedule`, `Open Items`, `Action Items`, plus `Meetings/`, `Presentations/`, `Docs/` |
| `02 Areas/Schedule/` | Area | Master schedule: deadlines, milestones, recurring meetings, OOO, weekly plans |
| `02 Areas/Meetings/` | Area | `Preparations/` and `Summaries/` for meetings not tied to one project |
| `02 Areas/People/` | Area | One note per colleague |
| `03 Resources/Presentations/` | Resource | Deck library: `Outlines/` and `Decks/` |
| `99 System/Templates/` | System | Daily, Weekly Plan, Weekly Review, Meeting Prep, Meeting, 1-on-1, Standup, Project Sync, Kickoff, Retrospective, Decision Review, Stakeholder Meeting, RCA, Presentation, Person, Area, Resource |

Each of these folders has its own `AGENTS.md` telling agents exactly what belongs there and how to maintain it.

## Agents

All three integrations use the same vault rules and workflow playbooks.

| File | Purpose |
|---|---|
| `AGENTS.md` | Canonical rules for any AI agent. Folder-level `AGENTS.md` files add local rules. |
| `CLAUDE.md` | Claude Code entry point; imports `AGENTS.md`. |
| `.github/copilot-instructions.md` | GitHub Copilot entry point; points to `AGENTS.md`. |

| Job | Claude Code subagent (the playbook) | Copilot custom agent |
|---|---|---|
| Classify and file inbox notes | `.claude/agents/para-router.md` | `.github/agents/para-router.agent.md` |
| Structure meeting notes, extract tasks | `.claude/agents/meeting-processor.md` | `.github/agents/meeting-processor.agent.md` |
| Build a prep note before a meeting | `.claude/agents/meeting-prep.md` | `.github/agents/meeting-prep.agent.md` |
| Sync a project and write a status update | `.claude/agents/project-status.md` | `.github/agents/project-status.agent.md` |
| Add frontmatter, tags and `[[links]]` | `.claude/agents/note-linker.md` | `.github/agents/note-linker.agent.md` |
| Move finished items to Archives | `.claude/agents/project-archiver.md` | `.github/agents/project-archiver.agent.md` |

Copilot agents and Codex skills follow the playbooks in `.claude/agents/`. Codex custom agents use matching names and load the corresponding skill.

| Command | Claude Code | Copilot prompt file |
|---|---|---|
| `/triage`: process the whole inbox | `.claude/commands/triage.md` | `.github/prompts/triage.prompt.md` |
| `/weekly-review`: PARA weekly review | `.claude/commands/weekly-review.md` | `.github/prompts/weekly-review.prompt.md` |
| `/new-project <name>`: scaffold a project | `.claude/commands/new-project.md` | `.github/prompts/new-project.prompt.md` |
| `/prep <meeting>`: prepare for a meeting | `.claude/commands/prep.md` | `.github/prompts/prep.prompt.md` |
| `/status <project>`: write a status update | `.claude/commands/status.md` | `.github/prompts/status.prompt.md` |

**Copilot setup:** use VS Code with GitHub Copilot Chat in **Agent** mode. Custom agents (`.github/agents/`) and prompt files (`.github/prompts/`) are picked up from the workspace. If they don't show up, check that your VS Code and Copilot extension are recent and that prompt files are enabled in settings.

### OpenAI Codex

Open the vault root as a Codex project in the app, IDE extension, or CLI. Trust the project when prompted so Codex can load its project configuration. Codex reads the root `AGENTS.md`, discovers Agent Skills in `.agents/skills/`, and loads optional custom agents from `.codex/agents/`.

| Workflow | Codex skill |
|---|---|
| Triage the inbox | `$para-router` |
| Run the weekly review | `$para-weekly-review` |
| Scaffold a named project | `$para-new-project` |
| Prepare an upcoming meeting | `$meeting-prep` |
| Process raw meeting notes | `$meeting-processor` |
| Refresh a project's status | `$project-status` |
| Add frontmatter and links | `$note-linker` |
| Archive inactive work | `$project-archiver` |

Add the target or date in the same prompt, for example `$meeting-prep Prepare for the Pricing Revamp sync on Thursday`. To delegate explicitly, ask Codex to use a named custom agent, for example “Use the meeting-prep subagent to prepare for Thursday's sync.” Skills can also run directly in the current session.

### OpenAI API

For an OpenAI Agents API integration with filesystem access, make the vault checkout available as the workspace and register its `.agents/skills` directory in `environment.capability_directories`. Start requests at the vault root so the skills can read the shared playbooks, templates, and folder rules. In a Responses API shell integration, attach the skills and make the same vault files available to the shell. A skill bundle contains workflow instructions, and the integration supplies access to the actual vault. [OpenAI API skill guide](https://developers.openai.com/api/docs/guides/tools-skills)

See `99 System/Conventions.md` for naming, frontmatter and tagging rules.

## Customizing
- Add templates in `99 System/Templates/` and list them in its `AGENTS.md`.
- Extend the tags or frontmatter values in `99 System/Conventions.md`. CI checks note `type`s against it.
- `.gitignore` already excludes Obsidian's per-device workspace files and OS junk.

## Contributing
Contributions are welcome! Read [CONTRIBUTING.md](.github/CONTRIBUTING.md) and the [Code of Conduct](.github/CODE_OF_CONDUCT.md). To check your changes locally:

```bash
python3 .github/scripts/check_vault.py
```

Report security issues privately; see [SECURITY.md](.github/SECURITY.md).

## License
[MIT](LICENSE)
