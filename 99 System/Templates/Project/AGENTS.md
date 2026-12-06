# AGENTS.md: project folder

This folder is one project. Read this before reading or writing anything here.

## Files
| File | Holds | Agents update it when |
|---|---|---|
| `<Project>.md` | Index: outcome, current status line, dashboard, stakeholders | Status changes; a new child note is added (link under `## Notes`) |
| `Status Log.md` | Dated status entries, newest first | User asks for a status update, or after a Project Sync meeting |
| `Schedule.md` | Milestones (planned vs actual), upcoming dates, plan changes | Any date/milestone is mentioned; mirror milestones to `02 Areas/Schedule/Schedule.md` |
| `Open Items.md` | Questions, risks, dependencies, issues (not tasks) | A meeting or note raises an unresolved question/risk; move resolved rows to `## Closed` |
| `Action Items.md` | Tasks with owner and due date | Any `- [ ]` task about this project appears anywhere; link back to its source |
| `Meetings/` | Preps and summaries for this project's meetings | Meeting notes about this project |
| `Presentations/` | Deck outlines and files for this project | Decks for this project |
| `Docs/` | Specs, RCAs, decision records, other working docs | Any other project document |

## Rules
- Keep the index's `## Current status` in sync with the newest `Status Log.md` entry, and `health` in frontmatter (`green` / `yellow` / `red`).
- A task lives in **one** place: `Action Items.md`. Meeting notes keep their copy but link to it.
- When the project ends, set `status: done` in the index and let `project-archiver` move the whole folder to `04 Archives/Projects/`.
