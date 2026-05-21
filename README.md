# Local AI Text Checker — Specs-Driven Vera Workflow PoC

This repository is a **proof of concept for a local specs-driven agentic development workflow** using **Vera + OpenCode + Gemma 4** in an **Edge AI / resource-constrained environment**.

The example application is a small Firefox extension with a local FastAPI backend connected to a local `llama.cpp`/Gemma endpoint. The application is intentionally simple; the main purpose is to validate the workflow.

The PoC was executed with **OpenCode running in Docker**, connected to a local Gemma model served on a **NVIDIA Jetson AGX Xavier 32GB**.

## Goal

Validate whether a local model can complete a small real-world software delivery cycle using a **specs-driven, slice-based workflow**:

```text
check → stage plan → slice plan → build → QA → security review → handoff
```

This PoC was executed with:

- **OpenCode** as the coding-agent interface, running in Docker.
- **Vera** as the specs-driven workflow structure.
- **Gemma 4 26B A4B IQ Q4_K_M** as the local coding model.
- **32k context window**.
- **NVIDIA Jetson AGX Xavier 32GB** as the Edge AI / constrained local execution target.
- Project-specific specs stored under `.agent-work/`.

## What This Validates

This PoC tests whether a local model can:

- follow structured project specs,
- use specs instead of long ad-hoc prompts,
- work one slice at a time,
- complete separate build, QA and security phases,
- avoid unnecessary abstractions,
- respect privacy and browser permission constraints,
- keep useful continuity through handoffs,
- operate within a 32k context window,
- run effectively in an Edge AI / resource-constrained environment,
- support a Docker-based OpenCode workflow against a local model endpoint.

## Example Application

The test application provides this flow:

```text
Firefox selected text
  → right click
  → "Check AI likelihood locally"
  → local FastAPI backend
  → local llama.cpp/Gemma endpoint
  → browser notification
```

The backend returns a cautious AI-likelihood signal.

## Important Disclaimer

**This is a probabilistic signal, not proof of AI authorship.**

The checker should not be used for academic punishment, hiring decisions, legal decisions, disciplinary action, automated moderation, or any situation requiring proof of authorship.

See [Limitations & Safety](docs/LIMITATIONS.md).

## Privacy Model

By default, the setup is local-only.

- No external APIs are used by default.
- No telemetry or tracking is implemented.
- No selected text is stored by the extension.
- No submitted text is persisted by the backend.
- Selected text is sent only to the backend URL configured by the user.

If the user configures a LAN or external backend URL, selected text will be sent to that configured endpoint.

See [Privacy Policy](docs/PRIVACY.md).

## Application Architecture

```text
Firefox extension
  └─ selected text via context menu
       ↓
FastAPI backend
  └─ POST /detect
       ↓
llama.cpp OpenAI-compatible endpoint
  └─ /v1/chat/completions
```

Default local ports:

```text
FastAPI backend: http://127.0.0.1:8765
llama.cpp:       http://127.0.0.1:8080
```

## Getting Started

### 1. Start llama.cpp

```bash
./llama-server \
  -m /path/to/your/model.gguf \
  --host 127.0.0.1 \
  --port 8080 \
  -c 4096
```

### 2. Start the Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

uvicorn main:app --host 127.0.0.1 --port 8765
```

Health check:

```bash
curl http://127.0.0.1:8765/healthz
```

Expected response:

```json
{
  "status": "ok"
}
```

### 3. Load the Firefox Extension

1. Open Firefox.
2. Go to `about:debugging`.
3. Click **This Firefox**.
4. Click **Load Temporary Add-on...**.
5. Select `extension-firefox/manifest.json`.

### 4. Configure the Backend URL

In the extension options, set:

```text
http://127.0.0.1:8765
```

### 5. Manual E2E Test

1. Open any webpage.
2. Select some text.
3. Right-click the selection.
4. Click **Check AI likelihood locally**.
5. Confirm that a notification appears.

## Specs-Driven Vera / OpenCode Workflow

The workflow is based on two conceptual areas:

```text
.opencode/commands/
.agent-work/
```

These files define the development workflow. They are not part of the application runtime.

### `.opencode/commands/`

Reusable OpenCode commands:

```text
/vera_check
/vera_stage_plan
/vera_slice_plan <slice>
/vera_build <slice>
/vera_qa <slice>
/vera_security <slice>
/vera_handoff <slice>
```

Only `/vera_build` is expected to modify application files. The other commands inspect, plan, review or summarize.

### `.agent-work/`

Project-specific workflow context.

Conceptual structure:

```text
.agent-work/
├── context/
│   └── index.md
├── requirements/
│   ├── workflow.md
│   ├── security.md
│   └── project/
│       ├── 00_project_brief.md
│       ├── 10_technical_spec.md
│       ├── 20_security_privacy_spec.md
│       └── 30_slice_backlog.md
├── stages/
│   └── current/
│       ├── 00_stage_context.md
│       ├── 10_build_plan.md
│       └── slices/
├── reviews/
│   ├── qa/
│   └── security/
└── handoffs/
```

Key files:

| File | Purpose |
|---|---|
| `.agent-work/context/index.md` | Context router. Tells Vera which project files matter. |
| `00_project_brief.md` | Project goal, scope, non-goals and success criteria. |
| `10_technical_spec.md` | Backend, extension and local model technical contract. |
| `20_security_privacy_spec.md` | Privacy, permissions and safety constraints. |
| `30_slice_backlog.md` | Slice list, acceptance criteria and out-of-scope items. |
| `stages/current/slices/` | Individual slice definitions used by Vera commands. |
| `reviews/qa/` | QA findings. |
| `reviews/security/` | Security findings. |
| `handoffs/` | Compact continuity summaries between sessions. |

## QA and Security Review

The QA and security phases may be implemented as direct OpenCode review commands or delegated to helper scripts/subagents.

Their role is limited to review:

- inspect diffs,
- compare against acceptance criteria,
- check privacy constraints,
- check browser permissions,
- check error handling,
- check safety wording,
- write findings.

They should not introduce new product scope or rewrite unrelated code.

## Implementation Slices

The PoC was implemented in these slices:

1. Repository baseline.
2. Minimal FastAPI backend.
3. Firefox extension MVP.
4. End-to-end documentation.
5. Reliability hardening.
6. Release preparation.

## Application Project Structure

```text
.
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
├── extension-firefox/
│   ├── manifest.json
│   ├── background.js
│   ├── options.html
│   ├── options.js
│   └── README.md
├── docs/
│   ├── PRIVACY.md
│   ├── LIMITATIONS.md
│   └── RELEASE.md
├── LICENSE
└── README.md
```

## Documentation

- [Privacy Policy](docs/PRIVACY.md)
- [Limitations & Safety](docs/LIMITATIONS.md)
- [Release Notes](docs/RELEASE.md)

## Status

This repository is a **workflow validation PoC**.

The local text checker is functional as an MVP. The main value is demonstrating that a constrained local model workflow can complete a multi-step delivery process with planning, implementation, QA, security review, documentation and release preparation.

The PoC was validated in an Edge AI-style setup using OpenCode in Docker and a local Gemma 4 model running on a Jetson AGX Xavier 32GB.

## License

MIT License.