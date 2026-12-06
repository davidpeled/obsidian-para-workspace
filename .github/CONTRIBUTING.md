# Contributing

Thanks for helping improve **obsidian-para-workspace**! This repo is a vault *template*, so most contributions are Markdown: templates, folder rules (`AGENTS.md`) and agent playbooks (`.claude/`).

## Ways to contribute
- **Report a problem**: an agent misroutes notes, a template is missing a field, or the docs are unclear. Open an issue using the bug template.
- **Suggest an idea**: a new template, agent, command or convention. Open a feature request first, so we can agree on the design before you write it.
- **Send a pull request**: fixes, new templates, better agent instructions, or support for other AI tools (Cursor, Codex, Copilot, ...).

## Ground rules
1. **Keep it a template.** Don't commit real notes, people, company names or personal data. Example content uses the `_Example` prefix.
2. **Stay tool-agnostic.** Rules for agents go in `AGENTS.md` files, which any tool can read. Tool-specific files only point to those rules and add tool wiring. Each job's playbook lives in `.claude/agents/` or `.claude/commands/`, and must have a thin GitHub Copilot wrapper in `.github/agents/<name>.agent.md` or `.github/prompts/<name>.prompt.md`. Add matching Codex agents in `.codex/agents/` and workflow skills in `.agents/skills/`. CI checks that the integrations are present.
3. **One source of truth.** If you change a convention, update `99 System/Conventions.md`, the affected `AGENTS.md` files, templates and agents in the same PR.
4. **Match the conventions.** Use ISO dates (`YYYY-MM-DD`), Obsidian `[[wikilinks]]`, Title Case folder names, and frontmatter keys from `99 System/Conventions.md`.
5. **Don't commit per-device Obsidian state.** That means `.obsidian/workspace*.json`, plugin caches, and themes nobody asked for. Only shared core settings belong in `.obsidian/`.

## Development
No build step is needed. To try your change:

```bash
git clone https://github.com/davidpeled/obsidian-para-workspace.git
cd obsidian-para-workspace
python3 .github/scripts/check_vault.py   # same check CI runs
```

Open the folder in Obsidian (**Open folder as vault**) to see the templates in action. To test agent changes, drop sample notes into `00 Inbox/`, run `/triage` (or your tool's equivalent), and check the result. Don't commit the sample notes.

## Pull requests
- Keep each PR focused on one change, and describe *why* the change is needed.
- Update `README.md` if you add or rename a template, agent or command.
- Add a line under `## [Unreleased]` in `CHANGELOG.md`.
- CI must pass (`check_vault.py`).

By contributing, you agree that your contributions are licensed under the [MIT License](../LICENSE), and you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
