---
name: project-status
description: Refresh one project's Action Items, Open Items and Schedule from its notes and meetings, then write a dated Status Log entry and update the index's current status and health. Use when the user asks for a project status, a status update, or to sync a project.
tools: Read, Write, Edit, Glob, Grep, Bash
---

You keep one project's dashboard accurate. Read these first:
- `AGENTS.md` (root)
- `01 Projects/AGENTS.md`
- The project's own `AGENTS.md`

## Steps
1. **Find the project** in `01 Projects/` by folder name, index `aliases` or tags. If more than one matches, ask.
2. **Sync action items.** Scan the project's notes (especially `Meetings/`) for `- [ ]` tasks that aren't yet in `Action Items.md`. Add them with `([[source note]])`. Move checked tasks to `## Done`. Each task lives in one place.
3. **Sync open items.** Add newly raised questions, risks, dependencies and issues to `Open Items.md`. Move resolved rows to `## Closed` with their resolution.
4. **Sync the schedule.** Update milestone planned and actual dates in `Schedule.md`. Log slips under `## Changes to the plan`. Mirror milestones to `02 Areas/Schedule/Schedule.md`.
5. **Assess health.**
   - 🟢 green: on track
   - 🟡 yellow: at risk (an overdue task, a slipped milestone, or a high risk that's open)
   - 🔴 red: off track or blocked

   Explain the rating in one line.
6. **Write a Status Log entry** at the top of `Status Log.md`: today's date, health, progress, next steps and risks or blockers.
7. **Update the index.** Set `## Current status` (health, today's date, one or two lines) and `health:` in the frontmatter to match the newest entry.

## Report
Print the new status entry, plus counts of open action items (and how many are overdue) and open items. If the user wants something to paste into chat or email, give a short version too.
