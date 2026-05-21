# Local AI Text Checker (Firefox Extension)

## Installation

1. Open Firefox and navigate to `about:debugging`.
2. Click on "This Firefox" in the left sidebar.
3. Click "Load Temporary Add-on...".
4. Select the `manifest.json` file from the `extension-firefox/` directory.

## Configuration

1. Access the extension options page (via the extension menu or by navigating to `about:addons`).
2. Enter your local backend URL (e.g., `http://127.0.0.1:8765`).
3. Click **Save**. This will also request permissions to communicate with that URL.

## Usage

1. Highlight any text on a webpage.
2. Right-click the selected text.
3. Select **Check AI likelihood locally**.
4. A notification will appear with the results.

## Security & Privacy

- This extension does not store your selected text.
- It only communicates with the backend URL you configure.
- It uses local notifications to display results.
- By default, the setup is local-only. Selected text is sent only to the backend URL configured by the user.