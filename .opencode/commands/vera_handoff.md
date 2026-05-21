---
description: Create local handoff for one slice
agent: plan
---

Create a local handoff summary for this slice: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md

Then inspect the current stage context, current build plan and requested slice file listed in `.agent-work/context/index.md`.

Inspect current git diff/status.

Write a handoff file under:

```text
.agent-work/handoffs/
```

Use a clear timestamped filename.

Include:

- objective
- files changed
- key decisions
- validation performed
- validation not performed
- security/privacy notes
- risks
- follow-up items
- suggested commit message
- human review checklist
- recommended next command

Do not include secrets or provider credentials.

Do not commit.

Do not push.
