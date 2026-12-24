# Published studio issue drafts and live workflow

The `.github` repository serves studio participants through a cohesive, easy-to-use process and clear communication within and between projects. It does not ship a customer-facing product.

The original 26 issues were seeded for review. Actual Project fields now track document Draft and task Inbox / Unchecked; the former title markers have been removed. [Live field authority and scope](live-project-fields.md) describes the implementation. Normalization Task #28 is an additional child of Plan #4. The Vision is the sole parentless issue; Mission → Vision, Plan → Mission, the two hubs and nine Tasks → Plan, and each guide → its hub. Native parents were verified during publication. Tasks are leaves. The studio Core Value remains [wiki documentation](https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Core-Values), referenced and explained by the Vision.

## Review register

| Record | Issue | Native parent |
| --- | --- | --- |
| VISION | [Vision â€” a cohesive studio participant experience](https://github.com/robert-kuropkat/.github/issues/2) | None — repository Vision |
| MISSION | [Mission â€” one accessible source for studio standards](https://github.com/robert-kuropkat/.github/issues/3) | #2 |
| PLAN | [Plan â€” studio standards and onboarding adoption](https://github.com/robert-kuropkat/.github/issues/4) | #3 |
| TRAIN-HUB-001 | [Studio Training Hub](https://github.com/robert-kuropkat/.github/issues/5) | #4 |
| TRAIN-001 | [Studio Developer Daily Workflow](https://github.com/robert-kuropkat/.github/issues/6) | #5 |
| TRAIN-002 | [Studio Document Hierarchy and Traceability](https://github.com/robert-kuropkat/.github/issues/7) | #5 |
| TRAIN-003 | [Studio Issue Fields and Section Reference](https://github.com/robert-kuropkat/.github/issues/8) | #5 |
| TRAIN-004 | [Studio Field Implementation Register](https://github.com/robert-kuropkat/.github/issues/9) | #5 |
| TRAIN-005 | [Family Studio GitHub Project Dashboards](https://github.com/robert-kuropkat/.github/issues/10) | #5 |
| TRAIN-006 | [GitHub Documentation and Publication Guide](https://github.com/robert-kuropkat/.github/issues/11) | #5 |
| REPO-HUB-001 | [Repository setup and studio standards](https://github.com/robert-kuropkat/.github/issues/12) | #4 |
| REPO-GUIDE-001 | [Repository naming and migration](https://github.com/robert-kuropkat/.github/issues/13) | #12 |
| REPO-GUIDE-002 | [Repository import and daily Git workflow](https://github.com/robert-kuropkat/.github/issues/14) | #12 |
| REPO-GUIDE-003 | [Git attributes ignore rules and game assets](https://github.com/robert-kuropkat/.github/issues/15) | #12 |
| REPO-GUIDE-004 | [Repository sites builds and GitHub Pro](https://github.com/robert-kuropkat/.github/issues/16) | #12 |
| REPO-GUIDE-005 | [Repository standards adoption backlog](https://github.com/robert-kuropkat/.github/issues/17) | #12 |
| REPO-GUIDE-006 | [Setup on a second device](https://github.com/robert-kuropkat/.github/issues/18) | #12 |
| REPO-00 | [[TASK]Document and trial the repository setup process](https://github.com/robert-kuropkat/.github/issues/19) | #4 |
| REPO-01 | [[TASK]Pilot attributes and asset handling](https://github.com/robert-kuropkat/.github/issues/20) | #4 |
| REPO-02 | [[TASK]Accept repository remote and branch naming](https://github.com/robert-kuropkat/.github/issues/21) | #4 |
| REPO-03 | [[TASK]Trial task branches and two laptop handoff](https://github.com/robert-kuropkat/.github/issues/22) | #4 |
| REPO-04 | [[TASK]Inventory and plan repository renames](https://github.com/robert-kuropkat/.github/issues/23) | #4 |
| REPO-05 | [[TASK]Decide code content and asset licensing](https://github.com/robert-kuropkat/.github/issues/24) | #4 |
| REPO-06 | [[TASK]Define site domain and download ownership](https://github.com/robert-kuropkat/.github/issues/25) | #4 |
| REPO-07 | [[TASK]Prove build and release automation within Pro limits](https://github.com/robert-kuropkat/.github/issues/26) | #4 |
| REPO-08 | [[TASK]Define add-on compatibility and integration](https://github.com/robert-kuropkat/.github/issues/27) | #4 |

## Authority and remaining gates

Issue publication is initial seeding for review, not acceptance or a readiness decision. The wiki remains the editable seeding source until canonical issue adoption is explicitly reviewed; after adoption, the wiki must be a derived reading view rather than a competing editable master. Do not blindly regenerate over independent issue edits.

`config/onboarding.json` and `config/repository-setup.json` record the actual hub/guide URLs. `config/published-issues.json` records all published issues and verified native parent mappings. Local generated manifests describe generator output only and do not themselves verify live relationships.

Document state and task Status now live in Family Studio Project fields; exclusive kind labels distinguish Documents and Tasks. The initial fields and three views are configured. Native issue types, reviewer assignments, accepted source revisions, and Ready/Done decisions remain separate review/implementation steps. No Task was closed or marked Ready by publication.

The nine repository setup Tasks cover shared studio process; any product-specific implementation needs a Task under that product repository’s own Vision/Mission. VN1 setup lives separately in [Production Plan #3](https://github.com/robert-kuropkat/boogie-woogie-woof-vn1/issues/3) and [Task #4](https://github.com/robert-kuropkat/boogie-woogie-woof-vn1/issues/4).
