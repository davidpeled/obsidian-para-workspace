# AGENTS.md: Vault operating rules

You are working inside an Obsidian vault organized with the **PARA** method for workplace knowledge. These rules apply to any AI agent. Read this whole file before moving, creating or editing notes.

## 1. Folder map

```
00 Inbox/                      raw captures, unprocessed
01 Projects/<Project>/         active, time-bound efforts (status, schedule, open items,
                               action items, Meetings/, Presentations/, Docs/)
02 Areas/                      ongoing responsibilities (no end date)
  Schedule/                    master schedule: deadlines, milestones, recurring meetings, OOO
  Meetings/                    preps + summaries for meetings not tied to one project
    Preparations/  Summaries/
  People/                      one note per colleague
03 Resources/                  reference material and topics of interest
  Presentations/               deck library: Outlines/, Decks/
04 Archives/                   inactive items (Projects/, Areas/, Resources/)
05 Daily/                      daily notes (YYYY-MM-DD.md) and weekly reviews
99 System/Templates/           note templates + the Project/ folder scaffold
```

## 1a. Folder-level AGENTS.md files

Many folders have their **own `AGENTS.md`** with rules specific to that folder (Schedule, Meetings, Presentations, Templates, each project folder). Before you create, move or edit a note in a folder, read the `AGENTS.md` in that folder and in each parent folder up to the root. The most specific one wins where they differ.

## 2. Routing decision tree

For each note in `00 Inbox/`, ask in order and stop at the first "yes":

1. **Is it about something already finished, cancelled or no longer relevant?** → `04 Archives/<Projects|Areas|Resources>/...`
2. **Does it belong to an active effort with a goal and a deadline?** (a launch, a migration, a hiring round, a deliverable) → `01 Projects/<Project>/`
3. **Does it relate to an ongoing responsibility I maintain?** (my team, 1:1s with a report, a service I own, budget, hiring as a function, career) → `02 Areas/<Area>/`
4. **Is it reference material or general knowledge?** (how-tos, articles, docs, tool notes, concepts) → `03 Resources/<Topic>/`
5. **Is it a daily log entry?** → append to `05 Daily/YYYY-MM-DD.md` instead of keeping a separate file.
6. **Still unsure?** Leave it in `00 Inbox/`, add `status: needs-review` to its frontmatter and a one-line reason in a `> [!question]` callout at the top. Never guess on ambiguous notes.

Tie-breakers:
- **Project beats Area.** If a note fits an active project and an area, file it in the project and link the area.
- **Most actionable wins.** Prefer Projects > Areas > Resources.
- **Meeting notes** about one project go in `01 Projects/<Project>/Meetings/`. All other meetings (1:1s, staff, cross-team, all-hands) go in `02 Areas/Meetings/Preparations/` (before) or `Summaries/` (after). Pick the meeting-type template listed in `99 System/Templates/AGENTS.md`.
- **Presentations** for an active project go in `01 Projects/<Project>/Presentations/`; everything else goes in `03 Resources/Presentations/`.
- **RCAs / postmortems** go in the project's `Docs/`, or in the area that owns the system (e.g. `02 Areas/Incidents/`).
- **Dates and deadlines** stay in their note, and are also copied as a line into `02 Areas/Schedule/Schedule.md` (and the project's `Schedule.md` if relevant).
- **Tasks** about a project are copied into that project's `Action Items.md`; unresolved questions/risks into its `Open Items.md`.
- **People notes** go in `02 Areas/People/` (one note per person).

## 3. Before you route

- List existing folders in `01 Projects/`, `02 Areas/`, `03 Resources/` and prefer an **existing** destination. Match by name, aliases and the `tags` of index notes.
- Create a new project/area/resource folder only when nothing fits, and only with a clear name. For a **project**, copy the whole `99 System/Templates/Project/` scaffold (see `01 Projects/AGENTS.md`). For an area or resource, create its index note from `Area.md` / `Resource.md`.
- A project needs an outcome and (ideally) a due date. If a "project" has neither, it is probably an area.

## 4. When you file a note

1. Move the file (keep its content; never delete user text).
2. Ensure frontmatter per `99 System/Conventions.md` (`type`, `status`, `created`, `tags`, `para`, and `project`/`area` link where relevant).
3. Add a link to the note from the parent index note under `## Notes` (if not already linked).
4. Fix the filename to follow naming conventions if it's a placeholder (e.g. `Untitled 3.md`).
5. Attachments referenced by the note stay in `99 System/Attachments/`; links use `[[...]]` so moves don't break them.

## 5. Archiving

A project is archived when its `status` is `done` or `cancelled`, or when the user says so. Move the **whole folder** to `04 Archives/Projects/`, set `status: archived` and `archived: YYYY-MM-DD` in its index note. Same for areas you no longer own and resources you no longer care about.

## 6. Hard rules

- Never delete notes. Archive instead.
- Never edit content inside `99 System/` except when asked.
- Never touch `.obsidian/` or `.git/`.
- Don't rename folders that already exist without asking.
- Preserve wikilinks: use Obsidian-style `[[Note Name]]`; if you rename a note, update links that point to it.
- Keep the user's wording. You may add frontmatter, headings, links and callouts, but don't rewrite their prose.
- At the end of any routing run, print a summary table: `note → destination (reason)`, plus a list of notes left in the inbox and why.

## 7. Agents available

Specialized agent playbooks live in `.claude/agents/` (Claude Code subagents). GitHub Copilot custom agents in `.github/agents/` and prompt files in `.github/prompts/` wrap the same playbooks. Codex uses project skills in `.agents/skills/` and optional custom agents in `.codex/agents/`. Other tools can read the playbooks directly.
- `para-router`: triage the inbox (sections 2–4).
- `meeting-processor`: structure meeting notes and extract action items.
- `meeting-prep`: build a prep note before a meeting from the project/person/previous meetings.
- `project-status`: refresh a project's status, schedule, open items and action items; write status updates.
- `note-linker`: frontmatter, tags and cross-links.
- `project-archiver`: section 5.
