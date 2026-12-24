# BWW normalization — first trial under Task #28

## Founder decision: retire legacy priority and sizing

After the first trial, the founder explicitly rejected P0/P1/P2 Priority and XS/S/M/L/XL Size as irrelevant to the current studio structure. Both fields were removed from the five existing studio Projects: BWW #11, studio idea board #8, Biff Blazzor #5, Livestream #13, and Introduction to Programming #14. This supersedes the earlier decision to retain those two legacy fields pending semantic mapping; their values are archived, not translated into another score.

Ten field definitions and their original option IDs/values, item values, and dependent view settings were captured in ignored local snapshots under `.local-output/retire-scoring-fields`. Dependent field columns/grouping/sorting were removed with the fields; the BWW and class “Prioritized backlog” views were renamed “Backlog.” All original memberships and other captured values remained unchanged. Personal Projects #1, #2, and #3 retained their field definitions, views, and captured item values unchanged. No personal repositories were normalized.

The founder subsequently confirmed removal of the newer Priority/Effort as well. All 17 studio scoring fields, including five unused numeric Estimate fields, are now retired. See [work selection and target dates](work-selection-and-dates.md) for the rationale and date-change practice; no replacement rank or size score is introduced.

## Authority and mutation boundary

The founder selected [Family Studio](https://github.com/users/robert-kuropkat/projects/15) as the canonical field authority and retained the [existing BWW Project](https://github.com/users/robert-kuropkat/projects/11) as a legacy view. This pass normalizes one five-issue ancestry chain from the demo repository. It does not claim the entire BWW hierarchy has been normalized or approved.

Only five `boogie-woogie-woof-demo` issue identities/types/body metadata and their Family Studio fields were changed. At the trial checkpoint, Project #11 received a coordination notice while keeping all original custom values. The subsequent founder-directed field retirement above intentionally removes only Priority/Size and updates their dependent views. Personal repositories and Projects were not modified. The two unrelated Doers-of-Stuff issues and merged VN1 pull request already present in Project #11 were left intact; PRs are not treated as document or Task issues.

## Before inventory

- Project #11 contains 170 items: 163 demo issues, four VN1 issues and one merged VN1 PR, plus two Doers-of-Stuff issues. The main BWW repository currently has no issues.
- Legacy Status usage: 8 In progress, 11 Children in Progress, 2 Done, 1 Backlog, 148 unset. One Done item is a merged PR; it is not a completed Task count.
- Demo Mission #1 has Priority P0 and Size XL. No semantic mapping was inferred. Its 31 December 2025 Steam target and capacity wording were retained for review.
- Native Task and Document types are available in the demo and VN1 repositories. The first five-issue trial adopts those native types and matching kind labels. Earlier pilot labels were a fallback during initial seeding, not proof that native types could never be supported by the account.
- Multiple-assignee Tasks, orphan issues, sparse acceptance/review content, ambiguous category/state usage, and the parent hierarchy require review before broader migration.

Full original issue bodies, assignees, labels, field/option IDs, views, workflows, and before/after values are preserved locally under `.local-output/normalization-bww`. Private product source text is not copied into this public report.

## Trial mapping

| Issue | Native type / body kind | Stable ID | Canonical fields |
| --- | --- | --- | --- |
| [Demo Vision #70](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/issues/70) | Document / Vision | VIS-BWWDEMO-001 | Draft; Status blank; phase undecided because the Vision spans Demo/Final |
| [Demo Mission #1](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/issues/1) | Document / Mission | MIS-BWWDEMO-001 | Draft; Phase Demo; Status blank |
| [Production Plan #129](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/issues/129) | Document / Production Plan | PLAN-BWWDEMO-001 | Draft; Phase Demo; Status blank |
| [Process Improvement #138](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/issues/138) | Document / Production Plan | PLAN-BWWDEMO-002 | Draft; Phase Demo; Status blank |
| [AI business-analysis Task #139](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/issues/139) | Task | TASK-BWWDEMO-001 | In progress; Phase Demo; Discipline Business and Marketing; Traceability Gap |

Every trial record has Studio project = Boogie, Woogie, Woof. Documents use Discipline Production. No priority, effort, dates, milestone, reviewer, or assignee was invented. Stable ID and Document kind stay body-authoritative; native issue type is authoritative for record class, with matching kind labels for existing saved filters.

The actual native chain is Task 139 → Plan 138 → Plan 129 → Mission 1 → parentless Vision 70. No reparenting was performed. Plan 138 organizes several efforts and therefore remains documentation rather than an executable parent Task. Vision 70 now links the canonical Core Value wiki and supplies a draft alignment rationale while retaining its original content.

## Review gaps retained

Task 139's In progress value preserves evidence of activity. It does not assert a passed Ready review. Its Traceability is Gap because ancestors have no accepted revision, the Mission schedule needs review, there are two assignees, and a bounded output, acceptance criteria, and named reviewer remain unresolved. Neither assignee was removed or promoted by assumption. No document was accepted, Task closed, or scope/deadline rewritten.

Demo issues #78 and #153 are non-Vision roots. They remain unresolved exceptions rather than receiving guessed parents. The two studio coordination issues in the legacy Project are not product-owned merely because they appear there. Broader documentation branches and Task-bearing parents need classification and appropriate requirements before migration.

## Saved view dependencies

Before retirement, Priority and Size were used in the existing views; their dependencies were inventoried before the founder-authorized removal. Prioritized backlog groups and sorts by Priority and displays Priority/Size. Next iteration groups by Priority. Current iteration, My items, and My Current Items display both fields. Roadmap displays Size. No saved view specifically filters for P0 or XL. This proves configuration, not historical user behavior or the origin of those values.

## Enrollment, validation, and rollback evidence

Family Studio's enabled default Auto-add sub-issues workflow enrolled the demo hierarchy when the Vision was added. Canonical membership rose from 31 to 192 issue items. Only five additional items were configured in this pass: **36 registered items, zero configuration errors, 36 with open review gates, and 156 unregistered intake items**. Unregistered items were not silently classified or assigned guessed state/priority/effort. Their presence is intake, not completed normalization.

The read-only validator now reports this coverage explicitly. Use `--require-complete` when full Project coverage is a gate; it fails while unregistered intake remains. It also checks native type compatibility for adopted records. Structural checks cannot approve semantic relevance or acceptance evidence.

Verification confirmed all 170 original legacy Project item IDs and queried custom field values were unchanged. For each trial issue, the original source body remains intact within the augmented body; original assignees, open/closed state, and native parent remain intact. Snapshots and the trial result support deliberate rollback/reconciliation; no bulk rollback command or force operation was applied.

```powershell
python tools/validate_project_fields.py --output .local-output/normalization-bww/canonical-validation.json
# Use this stricter gate before claiming full-Project normalization:
python tools/validate_project_fields.py --require-complete --output .local-output/normalization-bww/full-coverage.json
```

## Next slice

Review the five-issue trial before expanding into the full Process Improvement branch. Resolve one accountable executor for Task 139, its bounded deliverable and acceptance/reviewer, and the Mission's historical schedule and source acceptance. Then classify its sibling plans and leaf Tasks, review orphan ownership, and migrate only justified values. P0/P1/P2 and XS–XL have now been retired by founder decision; no remapping review is needed for those removed fields.

## Final scoring-policy clarification

The founder confirmed that no priority or size concept belongs in studio planning. Decision Record #29 captures that direction and rationale. Current field coverage is 37 registered issues plus 156 unregistered intake items; earlier 36-item counts record the first trial checkpoint. All 17 scoring fields are retired, while membership, other captured values, and personal Project definitions/views remain unchanged. Policy prompts were removed from active studio templates/guides and matching published issue bodies. Historical snapshots/comments retain what existed before the decision.
