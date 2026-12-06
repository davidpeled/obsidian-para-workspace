---
description: Process every note in 00 Inbox/ into PARA
agent: para-router
---

Process the whole inbox (`00 Inbox/`) following `AGENTS.md` and the playbook `.claude/agents/para-router.md`.

- Structure meeting notes with `.claude/agents/meeting-processor.md`.
- Afterwards, apply `.claude/agents/note-linker.md` to the files that moved.
- Finish with the summary table `note → destination (reason)` and the list of notes left in the inbox and why.
