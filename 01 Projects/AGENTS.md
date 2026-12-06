# AGENTS.md: 01 Projects

Each subfolder is one active project with an outcome and a deadline.

## Creating a project
1. Copy the whole folder `99 System/Templates/Project/` to `01 Projects/<Project Name>/`.
2. Rename `Project.md` to `<Project Name>.md`, fill `{{title}}`/`{{date}}` placeholders, and set `project: "[[<Project Name>]]"` in every child file.
3. Set `owner`, `due`, `area` in the index frontmatter. Add milestones to `Schedule.md` and mirror them to `02 Areas/Schedule/Schedule.md`.

## Routing into a project
Inside a project, follow that project's own `AGENTS.md`. In short: meetings → `Meetings/`, decks → `Presentations/`, specs/RCAs/decisions → `Docs/`, tasks → `Action Items.md`, unresolved questions/risks → `Open Items.md`, dates → `Schedule.md`.

## Health
`health: green | yellow | red` in each index. During the weekly review, list all projects with health, due date, open action items and open items count.
