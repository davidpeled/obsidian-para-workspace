---
description: Scaffold a new project folder from the Project template
argument-hint: <Project Name>
---

Create a new project named **$ARGUMENTS** following `01 Projects/AGENTS.md`:

1. If no name was given, ask for one. Use Title Case and no dates. Check that `01 Projects/$ARGUMENTS/` doesn't already exist.
2. Copy the whole `99 System/Templates/Project/` folder to `01 Projects/$ARGUMENTS/`, including the empty `Meetings/`, `Presentations/` and `Docs/` folders. Leave out the `.gitkeep` files unless the folder would otherwise be empty in git.
3. Rename `Project.md` to `$ARGUMENTS.md`. Replace `{{title}}` with the project name and `{{date:YYYY-MM-DD}}` with today's date in every file. Remove the "Rename this file" callout.
4. Set `project: "[[$ARGUMENTS]]"` in every child file.
5. Ask for the outcome, due date, owner and area (one question, all four at once). Fill the answers in, and leave a field blank if the user skips it.
6. If an area was given, link the project under that area's `## Active projects`. Mirror the due date and milestones to `02 Areas/Schedule/Schedule.md`.

Print the created file tree.
