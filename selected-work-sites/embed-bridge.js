(() => {
  const THRESHOLD = 6; // px
  const post = (payload) => {
    try {
      window.parent?.postMessage({ __selectedWork: true, ...payload }, '*');
    } catch (_err) {
      // ignore
    }
  };

  const scrollInfo = () => {
    const se = document.scrollingElement || document.documentElement || document.body;
    const max = Math.max(0, se.scrollHeight - se.clientHeight);
    const top = se.scrollTop || 0;
    return {
      top,
      max,
      atTop: top <= THRESHOLD,
      atBottom: top >= max - THRESHOLD,
    };
  };

  // Continuous position updates (optional but useful for debugging).
  window.addEventListener(
    'scroll',
    () => {
      const s = scrollInfo();
      post({ type: 'scroll', ...s });
    },
    { passive: true }
  );

  // Only signal at edges when the user keeps scrolling past the end.
  window.addEventListener(
    'wheel',
    (e) => {
      const s = scrollInfo();
      if (e.deltaY > 0 && s.atBottom) {
        // Stop scroll chaining to the parent document; let the portfolio advance slides instead.
        e.preventDefault();
        post({ type: 'edge', dir: 'down' });
      }
      if (e.deltaY < 0 && s.atTop) {
        e.preventDefault();
        post({ type: 'edge', dir: 'up' });
      }
    },
    { passive: false }
  );
})();
