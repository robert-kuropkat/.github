# Hierarchy alignment audit

## Findings and corrections

The demo wiki had two different Mermaid diagrams. They mixed intended ownership with influence: Analysis appeared under several ancestors, TDD under both GDD and Feature Briefs, and Character Sheets under Hub/Art/Sound. Core Value looked like a native issue parent. The shared written hierarchy had already adopted one parent; the drawings had not caught up.

- Both demo diagrams and the studio guide now render the same source from [document-hierarchy.mmd](document-hierarchy.mmd). Solid arrows are native ownership; dashed labeled arrows are contributing/influencing references. Core Value remains wiki-only; repository Vision is the only parentless issue. Each Task box represents separate leaves.
- VN1 Marketing Plan #15 moved from Production Plan #3 to Mission #2, matching the established Mission-owned marketing branch. Production and Marketing coordinate through explicit references.
- New [Art Design #22](https://github.com/robert-kuropkat/boogie-woogie-woof-vn1/issues/22), owned by the confirmed Artist, belongs to GDD #7 and owns art Task #13. No new asset production or approval is claimed.
- Release Plan #16 remains under Production Plan #3 and owns release Test Plan #17. This supporting branch is now explicit in the diagram and field reference. Technical Test Plan #10 remains under TDD #9. QA owns both plans; execution belongs to leaf Tasks.
- All 21 VN1 issues have explicit header-level `Informed by` and `Contributes to / informs` references, including `None recorded` where appropriate. These are canonical body links with rationale, not native fields, extra parents, reciprocal automation or blocking dependencies.
- Seventeen existing ownership-aware templates gained those header prompts. Marketing/Production templates now state their Mission parent and references; a Release Plan template defines its Production Plan parent. Shared hierarchy/field guides and their live training issues clarify the convention.

## Verification and maintenance

The live native parent of every VN1 issue was compared with the [explicit ownership contract](../config/vn1-hierarchy.json); all 21 matched. The canonical Project validator checks the opted-in contract and relationship headers as well as existing identity/parent/field rules. It still cannot approve relevance, source revisions or readiness. New issues must be deliberately added to the contract after choosing the appropriate owning branch.

Run `python tools/sync_hierarchy_diagram.py --check` to detect diagram drift; omit `--check` to synchronize managed blocks after editing the source. The three copies are demo Home, demo Document-Diagram, and studio Studio-Hierarchy-and-Traceability. Run `python tools/prepare_onboarding_issues.py --wiki ../Doers-of-Stuff.wiki --check` for generated training drafts, and `python tools/validate_project_fields.py` for live registered records.

The diagram is Mermaid text rendered by GitHub, not a separately maintained bitmap. The demo's legacy backlog remains unnormalized; this changes its documentation, not those historical issue parents. No personal repositories, source approvals, Task completion or native blocker relationships were changed.

## Review on GitHub

- [Demo diagram and legend](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/wiki/Document-Diagram)
- [Demo Home diagram](https://github.com/robert-kuropkat/boogie-woogie-woof-demo/wiki)
- [Studio hierarchy and traceability](https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Studio-Hierarchy-and-Traceability)
- [Studio field reference](https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Studio-Fields-and-Sections)
