---
description: Run Vera QA review for the current slice or diff
agent: qa
subtask: true
---

Run a Vera QA review for: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md
@.agent-work/requirements/20_stage_planning_rules.md

Then inspect the relevant project requirements and slice file listed in `.agent-work/context/index.md`.

Workflow:

1. If `vera-qa-scan .` is available, execute it.
2. If QA scan outputs are generated, read the latest files under `.agent-work/reviews/qa/`.
3. If `vera-qa-scan` is not available, continue with a manual QA review using git status, git diff and relevant source files.
4. Inspect only relevant source snippets if needed.
5. Produce a QA review.

Review policy:

- Do not edit files.
- Focus on the current diff and likely runtime issues.
- Distinguish current-diff issues from existing baseline issues.
- Ignore purely stylistic warnings unless they affect maintainability or correctness.
- Prioritize import errors, undefined names, typing/runtime risks, broken contracts, browser extension issues, backend runtime issues and obvious regressions.
- Security-specific findings should be referred to `/vera_security` unless they are simple QA-level issues.

Return:

## Executive summary

## Git state

## Tool findings

## Acceptance criteria checklist

## Runtime / integration risks

## Recommended follow-up

## Final verdict

End with exactly one:

- PASS
- PASS WITH NOTES
- CHANGES REQUESTED
