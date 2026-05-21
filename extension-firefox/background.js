chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "check-ai-likelihood",
    title: "Check AI likelihood locally",
    contexts: ["selection"]
  });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (info.menuItemId === "check-ai-likelihood") {
    const selectedText = info.selectionText;
    if (!selectedText) return;

    const data = await chrome.storage.local.get("backendUrl");
    const backendUrl = data.backendUrl;

    if (!backendUrl) {
      chrome.notifications.create({
        type: "basic",
        iconUrl: "about:blank",
        title: "Error",
        message: "Backend URL not configured. Please open options."
      });
      return;
    }

    try {
      const cleanBackendUrl = backendUrl.endsWith('/') ? backendUrl.slice(0, -1) : backendUrl;
      const response = await fetch(`${cleanBackendUrl}/detect`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: selectedText })
      });

      if (!response.ok) {
        // Handle specific status codes if needed, or just general error
        throw new Error(`Status ${response.status}`);
      }

      const result = await response.json();

      chrome.notifications.create({
        type: "basic",
        iconUrl: "about:blank",
        title: `AI Result: ${result.label.replace('_', ' ')}`,
        message: `${result.reason}\n\nConfidence: ${result.confidence}\n\n${result.warning}`
      });

    } catch (error) {
      chrome.notifications.create({
        type: "basic",
        iconUrl: "about:blank",
        title: "Local AI Text Checker error",
        message: "Backend unavailable or invalid response."
      });
    }
  }
});