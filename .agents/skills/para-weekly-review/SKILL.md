---
name: para-weekly-review
description: "Run the Obsidian PARA vault's weekly review, including inbox triage, project health, schedule, and next week's focus."
---

Read the vault root `AGENTS.md` and follow the weekly review procedure in
`.claude/commands/weekly-review.md`. Use the requested week ending date, defaulting
to today, and update the existing review for that date if present.

When the procedure refers to inbox triage or project archiving, read the
`para-router` or `project-archiver` skill's `SKILL.md` in `.agents/skills/`
and run that workflow directly. Archive projects marked done or cancelled.
Present stale projects as suggestions and get confirmation before moving them.
Report the review path and any unresolved decisions.
