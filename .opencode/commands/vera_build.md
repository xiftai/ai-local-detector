---
description: Build one approved slice
agent: build
---

Implement only this approved slice: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md

Then inspect the project requirements, current stage context, current build plan and relevant slice file listed in `.agent-work/context/index.md`.

If `$ARGUMENTS` is a file path, inspect that file.

If `$ARGUMENTS` is a slice name or number, find the matching slice under the slice directory listed in `.agent-work/context/index.md`.

If no target slice is provided, stop and ask for the slice target.

Rules:

- Implement only this slice.
- Keep diffs minimal and reversible.
- Do not implement future slices.
- Do not refactor unrelated code.
- Do not modify out-of-scope areas.
- Do not run destructive commands without explicit approval.
- Do not touch global OpenCode configuration.
- Do not add mocks, stubs or abstract adapters unless the slice explicitly asks for them.
- Do not add secrets, telemetry or external services.

Before editing, explain intended changes and affected files.

After editing, show:

1. changed files
2. diff summary
3. validation performed
4. validation not performed
5. remaining risks
6. recommended next command
