---
description: Run local Vera security review for the current slice or diff
agent: security
subtask: true
---

Run the local Vera security review for: $ARGUMENTS

Read:

@AGENTS.md
@.agent-work/context/index.md
@.agent-work/requirements/00_workflow_rules.md
@.agent-work/requirements/10_security_git_policy.md
@.agent-work/requirements/30_security_review_rules.md

Then inspect the relevant project security/privacy requirements and slice file listed in `.agent-work/context/index.md`.

Workflow:

1. If `vera-security-scan .` is available, execute it.
2. If a security pack is generated, read the path printed by the script.
3. If `vera-security-scan` is not available, continue with a manual security review using git status, git diff and relevant source files.
4. Inspect only relevant source snippets if needed.
5. Produce a defensive security review report.

Review policy:

- Focus on recent changes, scanner outputs and concrete repository evidence.
- Treat deterministic scanner findings as evidence, not final truth.
- Do not edit files.
- Do not invent vulnerabilities.
- Do not provide offensive exploitation steps.
- Do not provide payloads, evasion guidance, persistence, credential theft or instructions to attack third-party systems.
- If evidence is insufficient, classify the finding as `needs_human_review`.
- Prefer minimal safe remediation.

For browser/backend projects, check specifically:

- unnecessary browser permissions
- broad host permissions at install time
- selected text persistence
- external API calls by default
- backend binding to `0.0.0.0`
- permissive CORS
- sensitive text in logs or errors
- unsupported AI-authorship certainty claims

Return:

## Executive summary

## Findings

| Severity | Area | File | Verdict | Confidence | Rationale | Remediation |
|---|---|---|---|---:|---|---|

Use verdicts:

- `true_positive`
- `false_positive`
- `needs_human_review`

## False positives / ignored notes

## Recommended follow-up

## Final verdict

End with exactly one:

- PASS
- PASS WITH NOTES
- CHANGES REQUESTED
