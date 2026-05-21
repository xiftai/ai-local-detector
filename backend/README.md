# Local AI Text Checker - Backend

This is the FastAPI backend for the Local AI Text Checker. It receives text, sends it to a local `llama.cpp` instance, and returns a probabilistic AI-likelihood signal.

## Requirements

- Python 3.9+
- `fastapi`
- `uvicorn`
- `pydantic`
- `httpx`

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set environment variables (optional):
   ```bash
   export LLAMA_CPP_BASE_URL=http://127.0.0.1:8080
   export MAX_TEXT_CHARS=6000
   ```

## Running the server

```bash
uvicorn main:app --host 127.0.0.1 --port 8765
```

## API Endpoints

### `GET /healthz`
Checks if the backend is running.
Returns: `{"status": "ok"}`

### `POST /detect`
Analyzes text for AI likelihood.
**Request Body:**
```json
{
  "text": "your text here"
}
```
**Success Response:**
```json
{
  "label": "likely_human | uncertain | likely_ai",
  "ai_likelihood": 0.0,
  "confidence": "low | medium | high",
  "reason": "explanation",
  "warning": "This is a probabilistic signal, not proof of AI authorship."
}
```