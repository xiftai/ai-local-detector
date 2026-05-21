---
description: Create local PR draft summary
agent: plan
---

Create a local PR draft for: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md

Then inspect the current stage context, current build plan and relevant handoffs listed in `.agent-work/context/index.md`.

Inspect current branch, git status and recent commits.

Write a PR draft under:

```text
.agent-work/prs/
```

Use a clear timestamped filename.

Include:

- objective
- scope
- changes
- validation
- security/privacy notes
- risks
- reviewer checklist
- suggested PR title
- suggested PR description

Do not push.

Do not open a PR automatically.
