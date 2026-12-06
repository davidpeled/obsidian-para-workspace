#!/usr/bin/env python3
"""Structural checks for the obsidian-para-workspace template.

Run from anywhere: python3 .github/scripts/check_vault.py
Exits non-zero and lists every problem found. Standard library only.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_DIRS = [
    "00 Inbox", "01 Projects", "02 Areas", "03 Resources", "04 Archives",
    "04 Archives/Projects", "04 Archives/Areas", "04 Archives/Resources",
    "05 Daily", "99 System/Templates", "99 System/Templates/Project",
    "99 System/Attachments",
]
REQUIRED_FILES = ["README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "99 System/Conventions.md"]
# Files that are documentation, not notes, so they need no frontmatter.
DOC_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "Conventions.md"}
SKIP_DIRS = {".git", ".obsidian", ".github", ".claude", ".agents", ".codex", ".trash", "node_modules"}
FORBIDDEN_TRACKED = re.compile(r"(^|/)(\.DS_Store|Thumbs\.db|desktop\.ini)$|^\.obsidian/(workspace.*\.json|cache)")
WIKILINK = re.compile(r"\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]")

errors: list[str] = []


def err(path: Path | str, msg: str) -> None:
    rel = path.relative_to(ROOT) if isinstance(path, Path) else path
    errors.append(f"{rel}: {msg}")


def frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fm: dict[str, str] = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm


def allowed_types() -> set[str]:
    conv = (ROOT / "99 System/Conventions.md").read_text(encoding="utf-8")
    row = next((l for l in conv.splitlines() if l.startswith("| `type`")), "")
    cells = row.split("|")
    return set(re.findall(r"`([^`]+)`", cells[2])) if len(cells) > 2 else set()


def markdown_files() -> list[Path]:
    out = []
    for p in ROOT.rglob("*.md"):
        if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts):
            out.append(p)
    return sorted(out)


def check_structure() -> None:
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            err(d, "required folder is missing")
    for f in REQUIRED_FILES:
        if not (ROOT / f).is_file():
            err(f, "required file is missing")


def check_notes(md_files: list[Path]) -> None:
    types = allowed_types()
    if not types:
        err("99 System/Conventions.md", "could not parse the allowed `type` values")
    stems = {p.stem for p in md_files} | {p.name for p in ROOT.rglob("*") if p.is_file()}
    for p in md_files:
        text = p.read_text(encoding="utf-8")
        if p.name in DOC_NAMES:
            continue
        fm = frontmatter(text)
        if fm is None:
            err(p, "note has no YAML frontmatter")
            continue
        if "type" not in fm:
            err(p, "frontmatter is missing `type`")
        elif types and fm["type"] not in types:
            err(p, f"`type: {fm['type']}` is not listed in 99 System/Conventions.md")
        if "tags" not in fm:
            err(p, "frontmatter is missing `tags`")
        # Template links are filled in later, so only check links in real notes.
        if "99 System/Templates" in str(p.relative_to(ROOT)):
            continue
        # Ignore format examples in code spans, code blocks and HTML comments.
        prose = re.sub(r"```.*?```|`[^`\n]*`|<!--.*?-->", "", text, flags=re.S)
        for target in WIKILINK.findall(prose):
            name = target.strip().split("/")[-1]
            if name and "..." not in name and name not in stems and f"{name}.md" not in stems:
                err(p, f"broken wikilink [[{target}]]")


def _md_in(*dirs: str) -> set[str]:
    return {str(p.relative_to(ROOT)) for d in dirs for p in (ROOT / d).glob("*.md")}


def check_agents(readme: str) -> None:
    """Claude Code and GitHub Copilot wiring must exist, match each other and be documented."""
    referenced = set(re.findall(r"`(\.(?:claude/(?:agents|commands)|github/(?:agents|prompts))/[\w.-]+\.md)`", readme))
    present = _md_in(".claude/agents", ".claude/commands", ".github/agents", ".github/prompts")
    for ref in sorted(referenced - present):
        err("README.md", f"references {ref}, which does not exist")
    for extra in sorted(present - referenced):
        err(extra, "is not listed in README.md")
    for rel in sorted(present):
        p = ROOT / rel
        fm = frontmatter(p.read_text(encoding="utf-8"))
        if fm is None or not fm.get("description"):
            err(p, "needs frontmatter with a `description`")
        elif "/agents/" in rel and fm.get("name") != p.name.split(".")[0]:
            err(p, f"frontmatter `name` should be `{p.name.split('.')[0]}`")
    # Every Claude agent/command needs a Copilot counterpart, and vice versa.
    pairs = [(".claude/agents", ".github/agents", ".agent.md"), (".claude/commands", ".github/prompts", ".prompt.md")]
    for claude_dir, copilot_dir, suffix in pairs:
        claude = {Path(f).stem for f in _md_in(claude_dir)}
        copilot = {Path(f).name.removesuffix(suffix) for f in _md_in(copilot_dir)}
        for name in sorted(claude - copilot):
            err(f"{copilot_dir}/{name}{suffix}", f"missing Copilot counterpart of {claude_dir}/{name}.md")
        for name in sorted(copilot - claude):
            err(f"{claude_dir}/{name}.md", f"missing Claude counterpart of {copilot_dir}/{name}{suffix}")
        for f in _md_in(copilot_dir):
            if not f.endswith(suffix):
                err(f, f"Copilot files in {copilot_dir} must end with {suffix}")
    if not (ROOT / ".github/copilot-instructions.md").is_file():
        err(".github/copilot-instructions.md", "required file is missing")


def check_codex(readme: str) -> None:
    agents = {Path(p).stem for p in _md_in(".claude/agents")}
    skills = agents | {"para-new-project", "para-weekly-review"}
    for name in sorted(agents):
        path = ROOT / ".codex/agents" / f"{name}.toml"
        if not path.is_file():
            err(path, "missing Codex agent")
    for name in sorted(skills):
        path = ROOT / ".agents/skills" / name / "SKILL.md"
        if not path.is_file():
            err(path, "missing Codex skill")
            continue
        metadata = frontmatter(path.read_text(encoding="utf-8"))
        if not metadata or metadata.get("name") != name or not metadata.get("description"):
            err(path, "needs a matching skill name and a description")
        if f"`${name}`" not in readme:
            err(path, "skill invocation is not listed in README.md")


def check_tracked() -> None:
    try:
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    except (OSError, subprocess.CalledProcessError):
        return
    for f in files:
        if FORBIDDEN_TRACKED.search(f):
            err(f, "per-device or OS file should not be committed")


def main() -> int:
    md_files = markdown_files()
    check_structure()
    check_notes(md_files)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    check_agents(readme)
    check_codex(readme)
    check_tracked()
    if errors:
        print(f"✗ {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"✓ vault OK ({len(md_files)} Markdown files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
