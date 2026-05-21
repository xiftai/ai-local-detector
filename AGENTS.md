# AGENTS.md — Vera Project Instructions

## Project

This repository uses the Vera/OpenCode workflow.

Current project: **Local AI Text Checker**.

The MVP provides:

1. A Firefox extension that lets the user right-click selected text.
2. A local FastAPI backend that receives the selected text.
3. A backend call to a local llama.cpp OpenAI-compatible endpoint.
4. A cautious AI-likelihood result shown in the browser.

This is a small project intended to test Vera with a local Gemma model.

## Main rule

Build the smallest working version.

Do not over-engineer.

Do not add:

- mocks
- stubs
- abstract adapters
- provider registries
- React
- Vite
- TypeScript
- frontend frameworks
- databases
- auth
- telemetry
- analytics
- cloud services
- background page scanning
- browser overlays
- automatic website analysis

## Local model constraint

The coding agent may run with a local Gemma model and limited context.

Prefer:

- small diffs
- plain Python
- plain JavaScript
- obvious file names
- explicit acceptance criteria
- one slice at a time

Avoid:

- clever abstractions
- speculative future-proofing
- unnecessary tooling
- large generated files
- broad rewrites
- changing unrelated files

## Project context contract

This workflow is intentionally project-agnostic.

Commands should read generic Vera paths, not project-specific hardcoded paths.

Read first:

- `AGENTS.md`
- `.agent-work/context/index.md`
- `.agent-work/requirements/`

Do not assume AcademyAI files or concepts.

This project has no:

- ontology
- `system.md`
- Stage 3 runtime evidence loop
- proposal validation
- database
- migration layer
- FastAPI runtime package structure from AcademyAI

## OpenCode / Vera workflow

The normal flow is:

1. `/vera_check`
2. `/vera_stage_plan`
3. `/vera_slice_plan <slice>`
4. `/vera_build <slice>`
5. `/vera_qa <slice>`
6. `/vera_security <slice>`
7. `/vera_handoff <slice>`

Only implement during `/vera_build`.

Do not implement during check, planning, QA, security review or handoff.

## Slice discipline

For implementation:

- Implement only the requested slice.
- Do not implement future slices.
- Do not silently expand scope.
- Do not refactor unrelated code.
- Keep the diff minimal and reviewable.

If a spec conflicts with existing code:

1. Stop.
2. Explain the conflict.
3. Propose the smallest safe change.
4. Do not silently change product behavior.

## Product safety rule

Never claim that this tool proves whether text was written by AI.

Use this wording consistently:

> This is a probabilistic signal, not proof of AI authorship.

Do not position this project for:

- academic punishment
- hiring decisions
- legal decisions
- disciplinary action
- law enforcement
- automated moderation
- employee monitoring

## Backend constraints

Use:

- Python
- FastAPI
- Pydantic
- `httpx` or `requests`
- environment variables

Required endpoints:

- `GET /healthz`
- `POST /detect`

`POST /detect` receives:

```json
{
  "text": "selected browser text"
}
```

It returns:

```json
{
  "label": "likely_human | uncertain | likely_ai",
  "ai_likelihood": 0.0,
  "confidence": "low | medium | high",
  "reason": "short explanation",
  "warning": "This is a probabilistic signal, not proof of AI authorship."
}
```

The backend must call a local llama.cpp OpenAI-compatible endpoint.

Default:

```text
LLAMA_CPP_BASE_URL=http://127.0.0.1:8080
```

No external APIs are allowed by default.

## Firefox extension constraints

Use:

- plain JavaScript
- Manifest V3 compatible with Firefox
- context menu for selected text
- browser notifications for result display
- options page for backend URL configuration
- `browser.storage.local` only for backend URL

Do not store selected text.

Because the backend URL may point to localhost, LAN, or an external host, do not hardcode only localhost as an install-time host permission.

Use optional host permissions and request permission for the configured backend origin.

## Privacy constraints

The extension must not store selected text.

The backend must not persist submitted text.

Do not add telemetry.

Do not add external logging.

Do not call third-party APIs by default.

Do not expose the backend publicly by default.

Default backend bind address should be:

```text
127.0.0.1
```

not:

```text
0.0.0.0
```

## Repo hygiene

Do not commit:

- local model files
- `.env`
- virtual environments
- `node_modules`
- browser build artifacts
- temporary logs
- local cache directories
- generated extension packages unless explicitly requested

Do not commit or print secrets.
