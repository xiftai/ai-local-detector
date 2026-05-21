---
description: Generate or update the current stage build plan from local project context
agent: plan
---

Create or update the build plan for: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md
@.agent-work/requirements/20_stage_planning_rules.md

Then inspect all project requirements, source documents, stage paths and slice paths listed in `.agent-work/context/index.md`.

If any required referenced file is missing, stop and report the missing file.

Do not modify application code.

Use the current stage directory, build plan path and slice directory listed in `.agent-work/context/index.md`.

Update the current stage build plan and slice files only when needed.

Use small, reviewable slices.

For each slice include:

- objective
- source documents to inspect
- in scope
- out of scope
- likely files/directories affected
- implementation notes
- validation path
- QA focus
- security focus
- suggested commit message

After writing files, return:

1. source documents used
2. stage plan summary
3. slice files created or updated
4. assumptions
5. risks
6. recommended first slice
