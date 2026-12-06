---
description: Refresh a project's dashboard and write a status update
argument-hint: <project name>
---

Write a status update for project **$ARGUMENTS**.

Delegate to the `project-status` subagent. It syncs Action Items, Open Items and the Schedule, rates health, adds a dated entry to `Status Log.md`, and updates the index's `## Current status`. If no project was given, list the active projects in `01 Projects/` and ask which one to update.
