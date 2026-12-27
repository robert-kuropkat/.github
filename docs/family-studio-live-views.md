# Family Studio live dashboard register

## Live saved views

The following views are saved in the private Family Studio Project. Open these links while signed into an authorized GitHub account. All are views of the same canonical issue membership; a filter does not add/remove issues from the Project or grant repository access. `Studio project` classifies records and can be used to narrow a view; changing its option list is not project enrollment.

| View | Layout / grouping | Saved filter |
| --- | --- | --- |
| [Studio Tasks](https://github.com/users/robert-kuropkat/projects/15/views/2) | Board; Status columns | `label:"kind:task" is:open` |
| [Document Review](https://github.com/users/robert-kuropkat/projects/15/views/3) | Table; Document state | `label:"kind:document" document-state:Draft,"In review"` |
| [All Studio Records](https://github.com/users/robert-kuropkat/projects/15/views/4) | Table | No filter; all enrolled records |
| [VN1 process trial](https://github.com/users/robert-kuropkat/projects/15/views/5) | Table | `repo:robert-kuropkat/boogie-woogie-woof-vn1` |
| [My Tasks](https://github.com/users/robert-kuropkat/projects/15/views/6) | Table; Status | `label:"kind:task" is:open assignee:@me` |
| [Programming and Integration](https://github.com/users/robert-kuropkat/projects/15/views/7) | Table; Status | `label:"kind:task" is:open discipline:Programming` |
| [Art Production](https://github.com/users/robert-kuropkat/projects/15/views/8) | Board; Status columns | `label:"kind:task" is:open discipline:Art` |
| [Music and Audio](https://github.com/users/robert-kuropkat/projects/15/views/9) | Board; Status columns | `label:"kind:task" is:open discipline:"Music and Audio"` |
| [QA and Verification](https://github.com/users/robert-kuropkat/projects/15/views/10) | Table; Status | `label:"kind:task" is:open discipline:QA` |
| [Business and Marketing](https://github.com/users/robert-kuropkat/projects/15/views/11) | Table; Status | `label:"kind:task" is:open discipline:"Business and Marketing"` |
| [Mission and Release Roadmap](https://github.com/users/robert-kuropkat/projects/15/views/12) | Roadmap; Start date → Target date | `label:"kind:task" is:open status:Ready,"In progress",Blocked,Review` |
| [Traceability Exceptions](https://github.com/users/robert-kuropkat/projects/15/views/13) | Table | `label:"kind:task" is:open traceability:Unchecked,Gap,Stale` |
| [Missing Traceability](https://github.com/users/robert-kuropkat/projects/15/views/14) | Table | `label:"kind:task" is:open no:traceability` |
| [Blocked Tasks](https://github.com/users/robert-kuropkat/projects/15/views/15) | Table | `label:"kind:task" is:open status:Blocked` |
| [Tasks Awaiting Review](https://github.com/users/robert-kuropkat/projects/15/views/16) | Table | `label:"kind:task" is:open status:Review` |
| [Document Library](https://github.com/users/robert-kuropkat/projects/15/views/17) | Table; Document state | `label:"kind:document" document-state:Accepted,Superseded` |

The unused default **View 1** was removed. **All Studio Records** remains the full hierarchy/library and Mission/plan companion table; **VN1 process trial** remains the documented repository-focused pilot view. Accepted/Superseded documents now have a separate **Document Library**, while **Document Review** shows Draft/In review. Collapsed hierarchy remains the preferred browsing style where applicable; expand a parent to see its descendants. Nested display can show fewer top-level rows than the total records matched.

My Tasks uses `assignee:@me`, so each signed-in contributor sees their own assignments. It does not require a separate personal dashboard. Discipline views use the accountable Discipline, not the Contributors header. Start/Target dates remain actual/reviewed values; none were invented to populate the roadmap. The roadmap currently includes open Tasks in Ready/In progress/Blocked/Review across the studio; add a Studio project/Phase filter only when a particular release slice is selected.

Empty Blocked, Missing Traceability or Document Library queues can be correct. Open Inbox Tasks stay in task/discipline/personal queues and exception review, but are excluded from the committed-state roadmap. No issue state, assignee, parent, date or review acceptance was changed to make a dashboard look populated. The 156 legacy BWW intake records remain unnormalized and can be seen in All Studio Records; filtered operational views do not silently normalize them.

Stable ID and Document kind remain body metadata, so they are not independently filterable/displayable Project columns in this implementation. Open the issue header for them. Current view configuration is recorded in the [common field/view register](https://github.com/robert-kuropkat/.github/blob/main/config/project-fields.json).

## Verification

Twelve missing views created; one unused default removed; sixteen documented views remain. Filters/layouts/visible fields and table grouping were read back from the API. Board Status columns and roadmap Start date/Target date were saved/verified in the signed-in UI. My Tasks showed the current Founder queue and Traceability Exceptions showed the expected open unchecked/gap Tasks. Other users must verify their own @me view. No dummy issues, inferred dates, score fields or item membership changes were introduced.
