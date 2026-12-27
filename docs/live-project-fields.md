# Live studio Project fields

The private [Family Studio Project](https://github.com/users/robert-kuropkat/projects/15) is canonical for normalized studio workflow/planning fields. The existing [BWW Project](https://github.com/users/robert-kuropkat/projects/11) is a legacy view; its unretired values do not become a second authority.

## Work selection policy

The founder explicitly retired **Priority, Size, Effort, story points, and substitute ranking/size-estimation scores**. Work selection is expressed by what is actually being undertaken, with release decisions documenting what was deferred. A guessed size does not make a guessed date more accurate. Use reviewed, revisable Target dates and record why they change. See the [decision and rationale](work-selection-and-dates.md) and [Decision Record #29](https://github.com/robert-kuropkat/.github/issues/29).

Seventeen fields were removed from six studio Projects: legacy Priority/Size/unused numeric Estimate on BWW #11, studio ideas #8, Biff Blazzor #5, Livestream #13, and Introduction to Programming #14; plus the newer Priority/Effort on Family Studio #15. Original definitions, values, and view dependencies are preserved in ignored local audit snapshots. Personal Projects/repositories were not changed. Do not recreate these fields through a template or use labels to restore their scores.

## Actual canonical fields

| Field | Type / values | Use |
| --- | --- | --- |
| Status | Single-select: Inbox, Ready, In progress, Blocked, Review, Done, Cancelled | Tasks only; records actual workflow, not priority |
| Document state | Single-select: Draft, In review, Accepted, Superseded | Documents only; separate from execution |
| Studio project | Single-select: Studio Operations; Boogie, Woogie, Woof | All configured issues |
| Phase | Single-select: Concept, Demo, Final, Post launch, Shared | Applicable scope; leave undecided values blank |
| Discipline | Single-select: Programming, Art, Music and Audio, QA, Business and Marketing, Production, Documentation | Accountable discipline |
| Traceability | Single-select: Unchecked, Valid, Gap, Stale | Tasks only; requires evidence/review for Valid |
| Start date | Date | Actual start |
| Target date | Date | Reviewed commitment/checkpoint; record previous/replacement dates, reason, affected dependencies, and decision owner when changed |

Stable ID and Document kind stay canonical body metadata. Native Task/Document types are used where adopted (including the BWW trial and Decision Record); matching exclusive kind labels support the existing filters. Other seeded records still use their documented body/label fallback until native-type adoption. Parent, assignee, labels, milestone, and issue open/closed state remain native properties. No duplicate Record class or native-parent field is introduced.

## Views and access

- [Studio Tasks](https://github.com/users/robert-kuropkat/projects/15/views/2): board, `label:"kind:task" is:open`.
- [Document Review](https://github.com/users/robert-kuropkat/projects/15/views/3): table, `label:"kind:document" document-state:Draft,"In review"`, grouped by Document state and saved with the founder-preferred collapsed hierarchy; expand roots to read children.
- [All Studio Records](https://github.com/users/robert-kuropkat/projects/15/views/4): both state fields and identity/planning context; blank inapplicable state values are intentional.

Open private Project links in a browser signed in as `robert-kuropkat` or an authorized collaborator. The chat's embedded browser may be signed out even when Edge and GitHub CLI are authorized; GitHub then returns Page not found. Do not change Project visibility to work around sign-in.

GitHub's default Auto-add sub-issues workflow remains enabled. It enrolls children but does not classify or normalize them. Auto-close issue, Item added, Item closed, Pull request linked, and Pull request merged workflows in Family Studio are disabled. Review gates and field/closure synchronization remain manual. Existing BWW workflows are legacy and were not changed by this pass.

## Coverage and repository boundary

The configured register contains the original 31-item pilot, the five-issue BWW demo ancestry trial, Decision Record #29, and the nine VN1 narrative/technical/review/scoping records and five marketing/release planning records plus the Astro evaluation and independent showcase design Tasks, plus the opening Art Design document: **54 registered issues**. VN1 is the current process trial; broader BWW retrofit is paused. See the [VN1 review path](vn1-process-trial.md). Auto-add also enrolled 156 unregistered demo intake issues. They are not silently counted as normalized or Ready. The complete first-pass scope and review gaps are in [the BWW report](normalization-bww-first-pass.md).

The founder confirmed seven studio repositories: `.github`, `Doers-of-Stuff`, `boogie-woogie-woof`, `boogie-woogie-woof-demo`, `boogie-woogie-woof-vn1`, `DoS-IntroToProgramming`, and `biff-blazzor-series`. All other current repositories are personal, including previously undecided entries. A new repository requires explicit classification. The [allow-list](../config/repository-scope.json) defines the boundary; full personal/private inventory remains local. No Organization, repository transfer, rename, visibility/access, or billing change was made.

## Validation and review

```powershell
python tools/validate_project_fields.py --output .local-output/normalization-bww/canonical-validation.json
# Use this gate before claiming complete Project normalization:
python tools/validate_project_fields.py --require-complete --output .local-output/normalization-bww/full-coverage.json
```

The validator reads live Project fields, native type/label compatibility, unique IDs, ancestry, Task leaves, Vision/Core Value links, and unresolved review gates. It reports unregistered intake separately and never approves semantics or acceptance. `--require-complete` fails while intake remains unregistered. It also rejects any return of retired scoring fields. Zero configuration errors does not mean Ready or Accepted.

[project-fields.json](../config/project-fields.json) stores IDs and configured mappings for validation/export; it is not a competing editable copy of live workflow state. Exports must resolve current Project values and fail visibly on missing access. All source/reviewer/acceptance decisions remain readable review records; founder policy direction is captured in the Decision Record, whose written revision still awaits review.

## Early test planning in the VN1 trial

The [opening review pack](vn1-opening-review-pack.md) adds an early Test Plan with explicit review/build cases and roles. GDD #7 is In review with the Founder assigned; Task #8 is Review / Gap. New source/scoping records remain Draft/Inbox until their review gates pass. All four family invitations are accepted; selected contributors are natively assigned. QA is the primary owner of Test Plans; Founder retains final approval authority. Marketing and Release planning records are Draft with separate leaf decision Tasks.


## Dashboard rollout

All sixteen saved views are now documented in the [live dashboard register](family-studio-live-views.md). Twelve missing views were added and the unused default View 1 removed. Document Review is Draft/In review; Document Library is Accepted/Superseded. API-visible configuration is recorded in config/project-fields.json; roadmap dates and UI groupings were saved and verified. Charts/historical reports remain separate proposals.
