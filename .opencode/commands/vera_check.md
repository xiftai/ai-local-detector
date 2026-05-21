---
description: Check Vera local workflow setup and project context
agent: plan
---

Check the local Vera workflow setup.

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md
@.agent-work/requirements/20_stage_planning_rules.md

Then inspect the project requirements, stage context, build plan and source documents listed in `.agent-work/context/index.md`.

Do not edit files.

Do not assume project-specific filenames unless they are listed in `.agent-work/context/index.md` or the current slice file.

Return:

1. whether the local workflow structure is present
2. which project requirements are listed and present
3. which stage files are listed and present
4. which source documents are listed and present
5. current git branch and git status
6. any project-specific hardcoding that should be removed
7. whether it is safe to proceed to stage planning
8. recommended next command
