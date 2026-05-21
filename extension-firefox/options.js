document.addEventListener('DOMContentLoaded', async () => {
  const backendUrlInput = document.getElementById('backendUrl');
  const saveBtn = document.getElementById('saveBtn');
  const status = document.getElementById('status');

  // Load current setting
  const data = await browser.storage.local.get('backendUrl');
  if (data.backendUrl) {
    backendUrlInput.value = data.backendUrl;
  }

  saveBtn.addEventListener('click', async () => {
    const url = backendUrlInput.value.trim();
    status.textContent = '';
    status.className = '';

    // Simple validation
    if (!url.startsWith('http://') && !url.startsWith('https://')) {
      status.textContent = 'Error: URL must start with http:// or https://';
      status.className = 'error';
      return;
    }

    try {
      // Request permission for the new host
      const urlObj = new URL(url);
      const origin = `${urlObj.protocol}//${urlObj.host}`;
      
      const granted = await browser.permissions.request({
        origins: [`${origin}/*`]
      });

      if (granted) {
        await browser.storage.local.set({ backendUrl: url });
        status.textContent = 'Success: Backend URL saved and permissions granted.';
        status.className = 'success';
      } else {
        status.textContent = 'Error: Permission denied. Please allow access to the backend URL.';
        status.className = 'error';
      }
    } catch (e) {
      status.textContent = `Error: ${e.message}`;
      status.className = 'error';
    }
  });
});