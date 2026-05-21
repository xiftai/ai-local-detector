# Privacy Policy

## Overview
This project is designed with a privacy-first approach. We do not collect, store, or transmit any personal data.

## Data Handling
- **No Selected Text Persistence**: The Firefox extension does not store the text you select for analysis. The text is sent directly to your local backend and is not persisted by the extension or the backend.
- **No Telemetry**: We do not implement any analytics, tracking, or usage metrics.
- **No Third-Party Communication**: By default, no data is sent to any external services or cloud providers. All processing is intended to happen on your local machine.

## Configuration
The only persistent setting stored by the extension is the `backendUrl` used to communicate with your local FastAPI service.

## Security
All communication is intended to be local (localhost). If you configure a remote backend, you do so at your own risk.