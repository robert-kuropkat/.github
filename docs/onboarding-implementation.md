# Initial onboarding implementation

The six guides and onboarding index are in the sibling `Doers-of-Stuff.wiki` repository. Existing project issues remain the source for live requirements, design decisions, and Tasks. This first pass prepares the files and review process; native fields and actual issue relationships need GitHub configuration.

## What changed

- Added the wiki guides/navigation and reconciled the existing Requirements standard with Task-only execution.
- Updated Production Task, character documentation, Feature Brief, Mission, technical specifications/Test Plan, and Sound Props and Vehicles templates.
- Added five templates: common Document, Training Hub, Training Guide, Decision Record, and Defect Report. Core Value documentation stays in the studio wiki; its erroneous issue template is removed, and the Vision template identifies the repository’s parentless issue root.
- Added a local issue-body generator with a stable ID/source manifest. Generated internal content is ignored by Git.

Nonwork templates use explicit body metadata. They do not force an unconfigured native Document type or assume labels already exist. Retain the native Task type where supported; verify the creation result in the target repository. Once configured, native fields become authoritative according to the wiki field reference.

## Generate the training issues locally

Requires Python 3.10 or later and only the standard library. From this repository:

```powershell
python tools/prepare_onboarding_issues.py --wiki ../Doers-of-Stuff.wiki
python tools/prepare_onboarding_issues.py --wiki ../Doers-of-Stuff.wiki --check
```

The script produces `.local-output/onboarding-issues/00_Studio_Training_Hub.md`, six guide bodies, and `manifest.json`. It resolves wiki links to canonical wiki URLs and, where recorded in config, to the corresponding guide issue URLs. It validates input files, unique IDs/orders, local Markdown links and images, and detects stale or missing generated output. It never creates issues or establishes parents.

`config/onboarding.json` contains pending URL slots. Fill the hub `parent_issue_url` with the real mission-owned Production Plan URL. Create/review the hub manually in an appropriate internal repository, establish its native parent, and record its `issue_url`. Then create the six child guide issues using generated bodies and native parent relationships; record their actual URLs and regenerate. A pending slot is preserved visibly rather than replaced with a fictitious issue number. Rerun before posting to refresh the source hashes.

Local generation is for initial seeding. After the guide issues become authoritative, replace it with a read-only issue export pipeline and use the wiki as the reading/index view. Do not independently maintain two editable masters.

## Remaining live setup

1. Review the wiki field implementation register and inventory actual types, fields, labels, and access.
2. Use one canonical Studio Project for personal-repository metadata until organization issue fields are confirmed available. Create the Task/Document fallback labels only when needed and apply them consistently.
3. Adopt the task Ready/Done reviews, assign maintainers/reviewers, and validate native Mission-to-Vision ancestry plus the separate Core Value wiki reference and alignment rationale.
4. Configure the proposed shared, personal, discipline, review, roadmap, and traceability views.
5. Create and link the actual training issues, then backfill one real feature branch before wider migration.
6. Extend metadata/review sections to other specialized templates when adopted; implement validation and accepted-issue Word/PDF export as separately owned Tasks.

No commit, push, live issue creation, custom-field change, or dashboard installation is part of this local file update.

## Platform reference

[GitHub template configuration](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) describes front matter. [Native sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) establish parent relationships; body text alone does not.
