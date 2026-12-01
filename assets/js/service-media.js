// Legacy references retain their original online sources. Give offline viewers a clear label.
(() => {
  for (const img of document.querySelectorAll('main img[src^="https://"]')) {
    function unavailable() {
      const caption = 'Original reference photograph unavailable';
      img.alt = caption;
      img.src = '../assets/images/reference-unavailable.png';
      const tile = img.closest('[data-photo-view]');
      if (tile) tile.setAttribute('aria-label', caption);
    }
    img.addEventListener('error', unavailable, { once: true });
    if (img.complete && !img.naturalWidth) unavailable();
  }
})();

// The browser restores focus when a modal closes, before its queued close event.
// Keep a subsequent Tab or thumbnail selection from being undone by the shared viewer.
document.addEventListener("close", event => {
  const dialog = event.target;
  const next = document.activeElement;
  if (!dialog.matches("dialog.dh-view") || dialog.open || !next ||
      next === document.body || dialog.contains(next)) return;
  dialog.addEventListener("close", () => {
    if (next.isConnected && !dialog.open) next.focus({ preventScroll: true });
  }, { once: true });
}, true);
