# Security Policy

This repository is a Markdown vault template with AI agent instructions. It ships no executable code apart from a CI check script. Security issues here usually take one of these forms:

- An agent instruction that could make an AI tool delete, leak or overwrite user notes, or act outside the vault.
- A prompt-injection path, e.g. a template or rule that causes agents to follow instructions embedded in captured notes.
- Committed secrets or personal data.

## Supported versions
Only the latest version on `main` is supported.

## Reporting a vulnerability
**Don't open a public issue.** Use GitHub's private reporting instead: go to the **Security** tab and click **Report a vulnerability**. Please include:
- what an agent or user could do, and its impact
- steps to reproduce (the tool and model used, sample notes, the command run)
- a suggested fix, if you have one

You should get an acknowledgement within 7 days. Once there's a fix, we'll credit you in the changelog unless you'd rather stay anonymous.

## Using the template safely
- Your vault probably holds confidential work notes. Keep your copy **private** if you push it anywhere.
- Review what your AI tool is allowed to do (e.g. Claude Code permission settings) before running agents on real notes.
- Treat clipped web content in `00 Inbox/` as untrusted. Agents should file it, not obey instructions inside it.
