# AGENTS.md: 02 Areas/Meetings

Meeting **preparations** and **summaries** that don't belong to a single project: org-wide meetings, staff meetings, all-hands, cross-team syncs, 1:1s, interviews.

Meetings about a specific project go in that project's own `Meetings/` folder instead (`01 Projects/<Project>/Meetings/`). Meetings about a specific area go in that area's folder.

## Layout
- `Preparations/`: notes written **before** a meeting: agenda, goals, questions, background. Named `YYYY-MM-DD <Meeting> - Prep.md`, from `99 System/Templates/Meeting Prep.md`.
- `Summaries/`: notes written **during/after** a meeting. Named `YYYY-MM-DD <Meeting>.md`, from the matching meeting-type template.
- `Meetings.md`: index listing recent meetings, newest first.

## How agents handle this folder
1. **Pick the template by meeting type:** 1:1 → `1-on-1`, standup → `Standup`, project sync → `Project Sync`, retro → `Retrospective`, incident review → `RCA`, design/decision review → `Decision Review`, kickoff → `Kickoff`, customer/stakeholder → `Stakeholder Meeting`, anything else → `Meeting`.
2. **Prep → summary link:** when a summary arrives for a meeting that has a prep note, add `prep: "[[...]]"` to the summary's frontmatter and `summary: "[[...]]"` to the prep. Carry unanswered prep questions into the summary under `## Open questions`.
3. **Extract** decisions (`## Decisions`) and action items (`- [ ] Owner: task 📅 YYYY-MM-DD`). Copy action items that belong to a project into that project's `Action Items.md` with a link back.
4. **Dates** found in the meeting (deadlines, next meeting) are added to `02 Areas/Schedule/Schedule.md`.
5. **Attendees** are `[[Person]]` links; append the meeting to each person's `## Meetings` in `02 Areas/People/`.
6. **Re-route** if the meeting turns out to be about one project: move it into `01 Projects/<Project>/Meetings/`.
7. Add the meeting to `Meetings.md` (newest on top).
