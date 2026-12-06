# AGENTS.md: 03 Resources/Presentations

A library of presentations: decks I gave or received, slide outlines, speaker notes and reusable slides. It's a Resource because it's reference material I reuse.

A deck that is **being built for an active project** lives in that project's `Presentations/` folder until the project ends; then it's linked (not moved) from here so the library stays complete.

## Layout
- `Outlines/`: slide-by-slide outlines and speaker notes in Markdown, from `99 System/Templates/Presentation.md`. Named `YYYY-MM-DD <Audience> - <Topic>.md`.
- `Decks/`: exported files (`.pptx`, `.pdf`, `.key`) and a companion `.md` note per deck with the same name.
- `Presentations.md`: index table of all decks (date, title, audience, project, link).

## How agents handle this folder
- For every binary deck (`.pptx`, `.pdf`, `.key`) dropped in the inbox or here, create a companion note: `type: presentation`, `date`, `audience`, `project`/`area` link, `file: "[[Deck.pptx]]"`, and a 3–5 bullet summary if you can read it.
- Keep `Presentations.md` updated: one row per deck, newest on top.
- When asked to draft a presentation, write the outline in the right place (project's `Presentations/` if tied to a project, else `Outlines/`) using the Presentation template: one `## Slide N: Title` per slide, with bullets and `> Speaker notes`.
- Never edit binary deck files.
