---
description: Process every note in 00 Inbox/ into PARA
---

Process the whole inbox (`00 Inbox/`) by delegating to the `para-router` subagent. Follow the rules in `AGENTS.md`.

- Send meeting notes through `meeting-processor`.
- Afterwards, run `note-linker` on the files that moved.
- Finish with the summary table `note → destination (reason)` and the list of notes left in the inbox and why.

$ARGUMENTS
