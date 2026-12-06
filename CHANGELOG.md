# Changelog

All notable changes to this template are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Add Codex project skills and custom agents, plus OpenAI API setup guidance.

### Added
- Claude Code subagents in `.claude/agents/`: `para-router`, `meeting-processor`, `meeting-prep`, `project-status`, `note-linker`, `project-archiver`.
- Slash commands in `.claude/commands/`: `/triage`, `/weekly-review`, `/new-project`, `/prep`, `/status`.
- GitHub Copilot support: `.github/copilot-instructions.md`, custom agents in `.github/agents/` and prompt files in `.github/prompts/`, all wrapping the same playbooks.
- Open-source project files: LICENSE (MIT), contributing guide, code of conduct, security policy, issue and PR templates.
- CI vault-structure check (`.github/scripts/check_vault.py`).

## [0.1.0] - 2026-12-06

### Added
- Initial PARA vault structure, folder-level `AGENTS.md` rules, note templates and the project scaffold.
