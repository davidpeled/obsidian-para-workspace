# AGENTS.md: 99 System/Templates

Note templates used by Obsidian's Templates plugin (`{{title}}`, `{{date:...}}` placeholders) and by agents when they create notes. **Agents read these but don't edit them** unless the user asks.

When an agent creates a note from a template, it replaces `{{title}}` with the note title and `{{date:FORMAT}}` with today's date in that format.

## Which template to use

| Template | Use for | Lands in |
|---|---|---|
| `Daily.md` | Daily note | `05 Daily/YYYY-MM-DD.md` |
| `Weekly Plan.md` | Plan for the coming week | `02 Areas/Schedule/YYYY-Www.md` |
| `Weekly Review.md` | End-of-week review | `05 Daily/YYYY-MM-DD Weekly Review.md` |
| `Meeting Prep.md` | Before any meeting | project `Meetings/` or `02 Areas/Meetings/Preparations/` |
| `Meeting.md` | Generic meeting summary | project `Meetings/` or `02 Areas/Meetings/Summaries/` |
| `1-on-1.md` | 1:1 with a report, peer or manager | `02 Areas/Meetings/Summaries/` (linked from person) |
| `Standup.md` | Daily/weekly standup | team area or project `Meetings/` |
| `Project Sync.md` | Status meeting for one project | `01 Projects/<P>/Meetings/` |
| `Kickoff.md` | Project kickoff | `01 Projects/<P>/Meetings/` |
| `Retrospective.md` | Retro | project `Meetings/` or `02 Areas/Meetings/Summaries/` |
| `Decision Review.md` | Design/decision review, ADR-style | project `Docs/` or `Meetings/` |
| `Stakeholder Meeting.md` | Customer, vendor or exec meeting | project `Meetings/` or `02 Areas/Meetings/Summaries/` |
| `RCA.md` | Root cause analysis / incident postmortem | project `Docs/` or relevant area (e.g. `02 Areas/Incidents/`) |
| `Presentation.md` | Slide outline + speaker notes | project `Presentations/` or `03 Resources/Presentations/Outlines/` |
| `Project/` | **Folder scaffold** for a new project | copy to `01 Projects/<Project Name>/` |
| `Area.md`, `Resource.md`, `Person.md`, `Inbox Note.md` | As named | their PARA folder |
