# CLAUDE.md

This is an Obsidian vault using PARA. The full operating rules are in AGENTS.md and apply here:

@AGENTS.md

## Claude Code specifics

- Claude Code only auto-loads `CLAUDE.md`, so **read the nested `AGENTS.md` files yourself** (the folder you're writing to and its parents) before acting there.
- Use the subagents in `.claude/agents/` for their jobs: delegate inbox routing to `para-router`, meeting notes to `meeting-processor`, linking to `note-linker`, archiving to `project-archiver`, meeting prep to `meeting-prep`, project status to `project-status`.
- Slash commands: `/triage` processes `00 Inbox/`; `/weekly-review` runs the PARA weekly review; `/new-project <name>` scaffolds a project; `/prep <meeting>` prepares a meeting; `/status <project>` writes a status update.
- Use `git mv` when the vault is a git repo so history follows the file.
- Dates are ISO (`YYYY-MM-DD`). Use today's date from the environment.
