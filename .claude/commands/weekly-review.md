---
description: Run the PARA weekly review
---

Run the weekly review for the week ending today. Use `99 System/Templates/Weekly Review.md` and write it to `05 Daily/YYYY-MM-DD Weekly Review.md`.

1. **Inbox.** Run `/triage` (the `para-router` subagent). Record what was processed and what still needs review.
2. **Projects.** For each folder in `01 Projects/` (skip `_Example` folders), fill one row of the Projects table: health, due date, open action items, overdue count, open items. Flag anything 🟡 or 🔴.
3. **Archive.** Use `project-archiver` on projects with `status: done` or `cancelled`. List any stale projects as suggestions and ask before archiving them.
4. **Schedule.** In `02 Areas/Schedule/Schedule.md`, move past items to `## Past` and refresh `## This week` for the coming week.
5. **Areas check-in.** List each area in `02 Areas/` with anything that needs attention.
6. **Summary.** Draft wins, decisions and open threads from this week's daily notes and meeting summaries. Propose next week's focus as tasks.

Show the review note when done. Ask the user before archiving anything that wasn't explicitly marked done.

$ARGUMENTS
