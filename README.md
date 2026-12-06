# obsidian-para-workspace

A work-ready Obsidian vault template using the PARA method, with AI agents that file your notes, prepare meetings and track projects.

## Quick start

1. Clone this repo and open the folder in Obsidian (**Open folder as vault**).
2. In Obsidian, enable the core plugins **Templates** and **Daily notes** (settings are pre-configured in `.obsidian/`).
3. Drop anything new into `00 Inbox/`. Don't organize while capturing.
4. Run your agent (Claude Code, Codex, Cursor, etc.) from the vault root and ask it to process the inbox, e.g. `/triage` in Claude Code, or "process the inbox per AGENTS.md".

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

| File | Purpose |
|---|---|
| `AGENTS.md` | Canonical rules for any AI agent (tool-agnostic). Folder-level `AGENTS.md` files add local rules. |
| `CLAUDE.md` | Claude Code entry point; imports `AGENTS.md`. |
| `.claude/agents/para-router.md` | Classifies and files inbox notes. |
| `.claude/agents/project-archiver.md` | Moves finished projects/areas to Archives. |
| `.claude/agents/note-linker.md` | Adds frontmatter, tags and `[[links]]` to filed notes. |
| `.claude/agents/meeting-processor.md` | Turns meeting notes into tasks and files them under their project/area. |
| `.claude/agents/meeting-prep.md` | Builds a prep note before a meeting from project, people and past meetings. |
| `.claude/agents/project-status.md` | Syncs a project's action items, open items and schedule; writes status updates. |
| `.claude/commands/new-project.md` | `/new-project <name>`: scaffold a project folder. |
| `.claude/commands/prep.md` | `/prep <meeting>`: prepare for a meeting. |
| `.claude/commands/status.md` | `/status <project>`: refresh a project and write a status update. |
| `.claude/commands/triage.md` | `/triage` — process the whole inbox. |
| `.claude/commands/weekly-review.md` | `/weekly-review` — PARA weekly review. |

See [[99 System/Conventions]] for naming, frontmatter and tagging rules.

## Getting it from git

```bash
git clone <your-fork-url> obsidian-para-workspace
cd obsidian-para-workspace
```

`.gitignore` already excludes Obsidian's per-device workspace files and OS junk.
