---
description: Plan one slice before implementation
agent: plan
---

Plan this slice before implementation: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md
@.agent-work/requirements/20_stage_planning_rules.md

Then inspect the project requirements, current stage context, current build plan and relevant slice file listed in `.agent-work/context/index.md`.

If `$ARGUMENTS` is a file path, inspect that file.

If `$ARGUMENTS` is a slice name or number, find the matching slice under the slice directory listed in `.agent-work/context/index.md`.

If no target slice is provided, use the next recommended slice from the current build plan. If unclear, stop and ask for the slice target.

Also inspect source documents listed in `.agent-work/context/index.md` when relevant to this slice.

Do not edit application code.

Return:

- objective
- source documents used
- assumptions
- affected files/directories
- implementation approach
- validation commands
- QA focus
- security focus
- risks
- rollback notes
- explicit approval checkpoint before build
