# Vault conventions

## Naming
- Folders: Title Case, no dates (`Q1 Pricing Revamp`, `Platform Reliability`).
- Index notes: same name as their folder (`Q1 Pricing Revamp/Q1 Pricing Revamp.md`).
- Meeting notes: `YYYY-MM-DD Subject.md`.
- Daily notes: `YYYY-MM-DD.md` in `05 Daily/`.
- People: `Full Name.md` in `02 Areas/People/`.
- No placeholder names (`Untitled`, `New note`): agents rename these from the first heading or content.

## Frontmatter (YAML)
| Key | Values | Required |
|---|---|---|
| `type` | `project`, `area`, `resource`, `note`, `meeting`, `meeting-prep`, `person`, `daily`, `review`, `plan`, `rca`, `decision`, `presentation`, `status-log`, `open-items`, `schedule`, `action-items` | yes |
| `para` | `project`, `area`, `resource`, `archive` | for filed notes |
| `status` | `inbox`, `needs-review`, `active`, `on-hold`, `done`, `cancelled`, `archived` | yes |
| `created` | `YYYY-MM-DD` | yes |
| `due` | `YYYY-MM-DD` | projects |
| `archived` | `YYYY-MM-DD` | when archived |
| `project` / `area` | `"[[Index Note]]"` | child notes |
| `source` | URL | clips/resources |
| `aliases` | list | optional; helps routing |
| `tags` | list | yes (may be empty) |

## Tags
Use tags for **type of thing**, folders for **where it belongs**. Allowed starter tags (extend as you like, then update this list):
`project`, `area`, `resource`, `meeting`, `prep`, `1on1`, `standup`, `project-sync`, `kickoff`, `retro`, `stakeholder`, `rca`, `incident`, `presentation`, `schedule`, `weekly`, `status`, `open-items`, `tasks`, `person`, `daily`, `review`, `decision`, `idea`, `howto`, `reference`, `clip`

## Links
- Always Obsidian wikilinks: `[[Note]]`, `[[Note|alias]]`.
- Child notes link to their parent via frontmatter; parents list children under `## Notes`.
- Attachments live in `99 System/Attachments/`.

## Tasks
- `- [ ] task` with optional `📅 YYYY-MM-DD` due date (compatible with the Tasks community plugin).
