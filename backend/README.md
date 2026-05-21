# Local AI Text Checker Backend

Minimal FastAPI backend to interface between the Firefox extension and a local llama.cpp server.

## Features

- `GET /healthz`: Check backend status.
- `POST /detect`: Analyze text for AI likelihood.

## Configuration

Uses environment variables for configuration:

- `LLAMA_CPP_BASE_URL`: The URL of your local llama.cpp server (Default: `http://127.0.0.1:8080`).
- `MAX_TEXT_CHARS`: Maximum number of characters to analyze (Default: `6000`).

## Requirements

- Python 3.9+
- FastAPI
- Pydantic
- httpx or requests
- uvicorn

## Running

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
LLAMA_CPP_BASE_URL=http://127.0.0.1:8080 uvicorn main:app --host 127.0.0.1 --port 8765
```