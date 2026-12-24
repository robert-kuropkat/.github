# Live studio Project fields

The private [Family Studio Project](https://github.com/users/robert-kuropkat/projects/15) is the canonical workflow/metadata authority for this adoption pilot. The repositories belong to a personal GitHub account. Project fields and kind labels implement the documented fallback; organization-level issue types/fields are not configured.

## Actual fields and starting values

| Field | Type / allowed values | Applicability |
| --- | --- | --- |
| Status | Single-select: Inbox, Ready, In progress, Blocked, Review, Done, Cancelled | Tasks only; initially Inbox |
| Document state | Single-select: Draft, In review, Accepted, Superseded | Documents only; initially Draft |
| Studio project | Single-select: Studio Operations; Boogie, Woogie, Woof | All pilot issues |
| Phase | Single-select: Concept, Demo, Final, Post launch, Shared | Shared for common studio process; VN1 left blank pending phase decision |
| Discipline | Single-select: Programming, Art, Music and Audio, QA, Business and Marketing, Production, Documentation | Accountable discipline; existing explicit Task values retained where compatible |
| Priority | Single-select: Urgent, High, Medium, Low | Only explicit compatible draft priorities populated; other values undecided |
| Effort | Single-select: XS, S, M, L | Available; no estimates invented |
| Traceability | Single-select: Unchecked, Valid, Gap, Stale | Tasks only; initially Unchecked |
| Start date | Date | Available; unset until actual start is recorded |
| Target date | Date | Available; unset until reviewed commitment/checkpoint |

The new Project's built-in Status defaults were replaced before adding items; no existing Project's options were renamed or removed. Parent issue, Sub-issues progress, Repository, Labels, Assignees, and other native fields remain native. An Iteration field was not added.

Stable ID and Document kind remain **body-authoritative**, following the personal-account fallback. Unique IDs were allocated to all 31 issues. Vision, Mission, Production Plan, Training Guide, Training Hub, and Documentation Hub are the kinds used here. The last two name organizing documents, not work items. Exclusive `kind:task` / `kind:document` labels provide searchable classification while native types are unavailable. No new Record class Project field duplicates these labels.

`[DRAFT]` title markers were removed from the original 30 items once actual states were populated. A Task being in Inbox is not Ready. `Unchecked` acknowledges that structural ancestry is present without claiming a human reviewed relevance, accepted source revisions, capacity, reviewer, or evidence. Documents leave Status blank; Tasks leave Document state blank. No issue was closed or accepted during setup.

## Coverage and views

The Project includes the original 26 `.github` drafts, the four VN1 issues (including its existing Vision/Mission so the full chain is visible), and [normalization Task #28](https://github.com/robert-kuropkat/.github/issues/28). There are 20 Document items and 11 Task items. Existing repository Visions remain separate parentless roots.

- [**Studio Tasks**](https://github.com/users/robert-kuropkat/projects/15/views/2) — board, `label:"kind:task" is:open`, with task fields.
- [**Document Review**](https://github.com/users/robert-kuropkat/projects/15/views/3) — table, `label:"kind:document"`, showing Document state and native parent. This is a document library/review view; add a state filter when focusing on a subset.
- [**All Studio Records**](https://github.com/users/robert-kuropkat/projects/15/views/4) — table with both state fields, labels, parent, repository, discipline, and planning metadata. A blank inapplicable state is intentional.

The Project is private. A filtered view is not an access boundary; repository permissions continue to govern private issues. No family accounts were guessed or granted access. Workflow read-back found GitHub’s default **Auto-add sub-issues to project** enabled. It enrolls children but does not classify them or populate their fields, so new children still need intake validation. Auto-close issue, Item added to project, Item closed, Pull request linked to issue, and Pull request merged workflows are disabled. No automatic Ready/Done review approval, field population, or state/closure synchronization has been installed; maintain those decisions manually until separately tested.

## Studio and personal scope

The founder confirmed studio scope as `.github`, `Doers-of-Stuff`, `boogie-woogie-woof`, `boogie-woogie-woof-demo`, `boogie-woogie-woof-vn1`, `DoS-IntroToProgramming`, and `biff-blazzor-series`. All other current repositories are personal, including previously undecided repositories. Course/certification work, experiments, forks, and personal profile/site repositories keep their own purposes and workflows.

The machine-readable allow-list is [repository-scope.json](../config/repository-scope.json). The full inventory remains local to avoid unnecessarily publishing personal/private repository details. A new repository needs explicit classification. This is a governance boundary within the personal account; it does not transfer repositories, create a GitHub Organization, or change visibility/access/billing.

Only `.github` and VN1 issues were backfilled in the pilot. Broader studio migration belongs to Task #28. Personal repositories and their Projects were not modified. An Organization remains a possible future home for studio ownership/team access and organization-specific capabilities; its migration and plan costs need a separate decision.

## Normalization inventory and migration rules

Read-only field snapshots were saved under `.local-output/project-setup` before mutation. The existing Doers of Stuff idea Project uses mixed category/status values (Games, Features, Live Stream, Approved, Scheduled, In Progress, Completed, Ad Campaigns, Events, Community). Existing BWW Status options are Backlog, Children in Progress, In progress, In review, Done. Both initially had Priority P0/P1/P2 and Size XS/S/M/L/XL. Those values were snapshotted and subsequently retired under the founder decision below.

| Existing value or practice | Normalization rule |
| --- | --- |
| Games, Live Stream, Events, and other categories stored in Status | Classify purpose separately; do not translate a category into a task state |
| Backlog | Candidate Inbox only after classifying the issue as a Task |
| In progress / In review / Done | Candidate In progress / Review / Done only for Tasks, with evidence and closure checks |
| Children in Progress | Derived child progress; not evidence of the document's acceptance or a Task's own Status |
| Approved | Review what was approved; do not automatically infer document Accepted or Task Ready |
| Legacy P0/P1/P2 Priority | Retired by founder decision; do not recreate or remap |
| Legacy XS–XL Size | Retired by founder decision; do not recreate or remap |
| Owner, dates, estimates, source acceptance missing | Leave unresolved and report the gap; do not manufacture values |

Normalize one classified, reviewed branch at a time and retain before/after values. Existing studio Projects are legacy workflow views pending migration; they are not competing authorities for the pilot's new fields. Do not duplicate independently maintained operational values across Projects. Personal Projects are out of scope.

## Validation and remaining review

The read-only check found **31 issues, zero configuration errors, and 31 items with open review gates**. Those gates are expected: documents are draft, owner/reviewer assignments and acceptance are unresolved, and Tasks have not passed semantic traceability review. This result confirms field separation, allocated ID uniqueness, configured native parents, repository Vision roots, Task leaves, Mission ancestry, and Vision Core Value links. It does not validate the truth or relevance of every requirement.

Run from this repository with GitHub CLI authorized for Project reads:

```powershell
python tools/validate_project_fields.py --output .local-output/project-setup/validation.json
```

The validator is read-only and reports live drift; it does not grant Ready, change Traceability to Valid, accept documents, or overwrite issue edits. Review the output rather than treating exit 0 as readiness. Date, reviewer, criteria-to-evidence mapping, exception decisions, and semantic alignment still need human review.

[project-fields.json](../config/project-fields.json) records exact Project/field/option/item IDs and initial mappings for export and validation. It is an implementation mapping, not a second editable copy of live workflow state. An exporter must resolve the live canonical Project values and fail visibly if access is missing. GitHub issue open/closed state remains distinct from task Status.

## Opening private Project links

The Project and its saved views are private and the URLs are valid. GitHub may show Page not found when a browser is signed out or using a different account. GitHub CLI authorization is separate from browser sign-in; signing in on Edge does not sign in the chat's embedded browser. Open these links in a browser signed in as `robert-kuropkat` (or an explicitly authorized collaborator). Do not make the Project public to work around a browser-session problem.

- [Family Studio](https://github.com/users/robert-kuropkat/projects/15)
- [Studio Tasks](https://github.com/users/robert-kuropkat/projects/15/views/2)
- [Document Review](https://github.com/users/robert-kuropkat/projects/15/views/3)

The saved filters quote label names containing colons. Browser verification found all 11 Tasks in Inbox. Document Review uses hierarchy display, so collapsed Vision roots can hide child rows; expand the hierarchy to review descendants. Turning hierarchy off would show 20 flat document rows, but that optional shared layout change was not saved.

## BWW normalization follow-up

The founder retained Family Studio as canonical and BWW Project #11 as a legacy view. A five-issue demo branch now uses native Task/Document types, unique body IDs, and canonical fields; the legacy fields remain unchanged. Auto-add enrolled additional unnormalized descendants, so coverage is now reported separately: 36 registered items validated without configuration errors, and 156 additional intake items. See the [first-pass report](normalization-bww-first-pass.md) for exact scope, retained review gaps, and view dependencies. Earlier 31-item counts above describe the initial rollout, not current full Project coverage.

## Founder decision: retire legacy priority and sizing

After the first trial, the founder explicitly rejected P0/P1/P2 Priority and XS/S/M/L/XL Size as irrelevant to the current studio structure. Both fields were removed from the five existing studio Projects: BWW #11, studio idea board #8, Biff Blazzor #5, Livestream #13, and Introduction to Programming #14. This supersedes the earlier decision to retain those two legacy fields pending semantic mapping; their values are archived, not translated into another score.

Ten field definitions and their original option IDs/values, item values, and dependent view settings were captured in ignored local snapshots under `.local-output/retire-scoring-fields`. Dependent field columns/grouping/sorting were removed with the fields; the BWW and class “Prioritized backlog” views were renamed “Backlog.” All original memberships and other captured values remained unchanged. Personal Projects #1, #2, and #3 retained their field definitions, views, and captured item values unchanged. No personal repositories were normalized.

Family Studio's newer Priority (Urgent/High/Medium/Low) and Effort (XS/S/M/L) are a separate pending clarification. They have not been removed or silently retained as an approved replacement. Do not recreate the retired legacy fields through a template or migration script.
