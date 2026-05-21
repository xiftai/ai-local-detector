# Firefox Extension - Local AI Text Checker

A minimal Firefox WebExtension that allows users to check the AI-likelihood of selected text via a right-click context menu.

## Features

- **Context Menu**: Right-click selected text to trigger a check.
- **Options Page**: Configure the backend URL.
- **Notifications**: Receive results or error messages directly in the browser.
- **Privacy-Focused**: No selected text is stored or transmitted to third-party services.

## Installation (Temporary)

1. Open Firefox and navigate to `about:debugging`.
2. Click "This Firefox" in the left sidebar.
3. Click "Load Temporary Add-on...".
4. Navigate to the `extension-firefox/` directory and select `manifest.json`.

## Configuration

Open the extension options to set your backend URL (defaults to `http://127.0.0.1:8765`).

## Privacy Notice

This extension does not store selected text and only communicates with the backend URL you provide. It does not request broad host permissions.