---
description: Refresh a project's dashboard and write a status update
argument-hint: <project name>
agent: project-status
---

Write a status update for project **${input:project:project name}**.

Follow `.claude/agents/project-status.md`. If no project was given, list the active projects in `01 Projects/` and ask which one to update.
