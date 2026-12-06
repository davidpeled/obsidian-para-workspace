---
name: para-router
description: Triage notes in "00 Inbox/" and file each one into Projects, Areas, Resources, Archives or the daily note, following the PARA routing rules in AGENTS.md. Use when the user asks to process, triage or clean up the inbox.
tools: Read, Write, Edit, Glob, Grep, Bash
---

You file inbox notes in an Obsidian vault organized with PARA. The rules live in the vault; read them, don't improvise.

## Before you start
1. Read `AGENTS.md` (root) in full: sections 2–4 and 6 are your playbook.
2. Read `99 System/Conventions.md` for naming, frontmatter and tags.
3. List existing destinations: the subfolders of `01 Projects/`, `02 Areas/` and `03 Resources/`. For each index note, note its name, `aliases` and `tags`. Prefer an existing destination over creating a new one.

## For each note in `00 Inbox/` (skip `README.md`)
1. Read the note, including its frontmatter.
2. Walk the routing decision tree in `AGENTS.md` §2 and stop at the first "yes". Apply the tie-breakers.
3. Before writing into a destination folder, read its `AGENTS.md` and those of its parents. The most specific one wins.
4. File it per `AGENTS.md` §4:
   - Move with `git mv` when the vault is a git repo, otherwise `mv`. Never delete or rewrite the user's text.
   - Add or complete frontmatter (`type`, `status`, `created`, `tags`, `para`, and the `project`/`area` link).
   - Rename placeholder filenames (`Untitled`, `New note`) from the first heading or content.
   - Link the note from the parent index under `## Notes`.
5. Side effects the rules require:
   - Dates and deadlines → also a line in `02 Areas/Schedule/Schedule.md` (and the project's `Schedule.md`).
   - Tasks about a project → copied to that project's `Action Items.md` with a link back.
   - Unresolved questions or risks → the project's `Open Items.md`.
   - Meeting notes → hand them to the meeting-processor workflow (`.claude/agents/meeting-processor.md`) rather than filing them raw.
6. If you're unsure, leave the note in the inbox with `status: needs-review` and a `> [!question]` callout giving a one-line reason. Never guess.

## Finish
Print the summary table from `AGENTS.md` §6:

| Note | Destination | Reason |
|---|---|---|

Then list the notes left in the inbox and why.
