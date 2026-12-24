---
name: 'TDD: Test Plan'
about: 'Reusable verification plan with task-based execution'
title: '[TDD] Test Plan'
labels: _Technical Design
assignees: ''
---

## Identity and ownership

**Record class:** Document  
**Document kind:** Test Plan  
**Stable ID:** TEST-###  
**Document state / revision:** Draft / r1  
**Studio project / phase:** [Project / phase]  
**Owner / reviewer:** [Accountable maintainer / reviewer]  
**True parent:** [Owning TDD or Release Plan issue URL; establish the native relationship]  
**Informed by:** [Source issue URLs and what they contribute; None recorded if absent]  
**Contributes to / informs:** [Affected issue URLs and purpose; references, not extra parents or blockers]  
**Canonical issue:** [This issue URL after creation]

**Parent contribution:** [Explain which parent outcome this document supports.]

This is documentation. Use linked Tasks for authoring, research, implementation, asset production, or verification. Body metadata is the rollout fallback; do not assume it creates native fields or relationships.

# Overview

[Verification scope, risks, excluded cases, source requirement/specification revisions, and coverage. Test Plans and specs are sibling documents; use verifies links rather than a second parent.]

The studio QA contributor is the primary Test Plan maintainer; use the confirmed account recorded for the studio/project. Founder retains final scope/technical/release approval. Plan ownership is separate from the executor of each linked Task.

## Early review and build coverage

Create the initial plan with the first design/scene brief. Separate written-source review cases from cases requiring implemented assets or a playable build. Identify the review/execution role and decision authority for each case. Record Not run or Blocked honestly; do not report baseline results as feature coverage. Test cases remain documentation, and executing them requires linked Tasks.

## Setup

[Supported build, environment, hardware, test data, preconditions, instrumentation, and reset/cleanup. The execution Task records the actual build and environment used.]

## Steps and Desired Outcome

| Case ID | Source R / AC IDs | Setup and action | Expected result and pass condition | Review / execution role | Evidence to capture |
| --- | --- | --- | --- | --- | --- |
| CASE-01 | [IDs] | [Repeatable steps] | [Observable result, units and boundary] | [Actual role/account and final decision owner] | [Logs / capture / measurements] |

Define regression scope and functional, accessibility, performance, or player-experience procedures as applicable. Do not mix an enjoyment observation with a functional pass result.

## Exit criteria and execution

[Required coverage, allowed exceptions and decision owner. Mark only unresolved prerequisites as blockers.]

| Execution Task | Build or asset revision | Results and evidence | Reviewer decision |
| --- | --- | --- | --- |
| [Native child Task URL] | [Actual identifier] | [Case results] | [Reviewer / date / outcome] |

This plan is reusable documentation. Preparing data, running cases, analyzing results, and retesting are Tasks. Failed results retain their evidence and link a Defect Report plus valid repair/verification Tasks.

## Review and change history

| Revision | Reviewer and decision | Reason and downstream impact |
| --- | --- | --- |
| r1 | [Name / date / Draft, In review, Accepted, or Superseded] | [Change and affected issues] |
