# Release Notes - MVP

## Initial Release
This is the first minimal version (MVP) of the Local AI Text Checker.

## Features
- **Firefox Extension**: Right-click selected text to check AI likelihood.
- **Local Backend**: FastAPI server to process requests.
- **Local AI Integration**: Connects to a local llama.cpp server.
- **Privacy-First**: No telemetry, no cloud, no text storage.

## Setup Instructions

### 1. Backend Setup
1. Ensure you have a local `llama.cpp` server running (OpenAI-compatible) at `http://127.0.0.1:8080`.
2. Install Python dependencies:
   ```bash
   pip install fastapi uvicorn httpx pydantic
   ```
3. Run the backend:
   ```bash
   uvicorn main:app --host 127.0.0.1 --port 8000
   ```

### 2. Extension Setup
1. Open Firefox and go to `about:debugging`.
2. Click "This Firefox" and select "Load Temporary Add-on...".
3. Select the `manifest.json` file in the `extension-firefox/` directory.
4. Open the extension options to configure your backend URL (default: `http://127.0.0.1:8000`).

## Disclaimer
Please read the [Limitations and Safety Disclaimer](docs/LIMITATIONS.md) before use.