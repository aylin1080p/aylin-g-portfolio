document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-selected-work-root]').forEach((root) => {
    const track = root.querySelector('[data-selected-work-track]');
    const buttons = [...root.querySelectorAll('[data-selected-work-trigger]')];
    const slides = [...root.querySelectorAll('[data-selected-work-slide]')];
    const stage = root.querySelector('.selected-work-stage');
    if (!track || !buttons.length || !slides.length || !stage) return;

    const frames = slides.map((slide) => slide.querySelector('iframe'));
    let activeIndex = 0;
    let isDesktop = window.matchMedia('(min-width: 992px)').matches;
    const pendingScrollMode = frames.map(() => null); // 'top' | 'bottom' | null
    let transitionLock = 0;

    const syncTrack = (behavior = 'auto') => {
      track.scrollTo({ left: activeIndex * track.clientWidth, behavior });
    };

    const getScrollEl = (index) => {
      const frame = frames[index];
      if (!frame) return null;
      try {
        const doc = frame.contentDocument;
        if (!doc) return null;
        return doc.scrollingElement || doc.documentElement || doc.body;
      } catch (_err) {
        // Cross-origin or blocked.
        return null;
      }
    };

    const getScrollInfo = (index) => {
      const se = getScrollEl(index);
      if (!se) return null;
      const max = Math.max(0, se.scrollHeight - se.clientHeight);
      const top = se.scrollTop || 0;
      return { se, top, max };
    };

    const setScroll = (index, mode) => {
      const info = getScrollInfo(index);
      if (!info) {
        pendingScrollMode[index] = mode;
        return;
      }
      pendingScrollMode[index] = null;
      info.se.scrollTop = mode === 'bottom' ? info.max : 0;
    };

    const scrollByDelta = (index, delta) => {
      const info = getScrollInfo(index);
      if (!info) return delta;
      const start = info.top;
      const target = Math.max(0, Math.min(info.max, start + delta));
      info.se.scrollTop = target;
      return delta - (target - start); // leftover
    };

    const setActive = (index, behavior = 'smooth', { scrollMode = 'top' } = {}) => {
      activeIndex = Math.max(0, Math.min(index, slides.length - 1));
      buttons.forEach((button, buttonIndex) => {
        const active = buttonIndex === activeIndex;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      syncTrack(behavior);
      setScroll(activeIndex, scrollMode);
    };

    const moveSlide = (direction) => {
      const target = activeIndex + direction;
      if (target < 0 || target >= slides.length) return false;
      setActive(target, 'smooth', { scrollMode: direction > 0 ? 'top' : 'bottom' });
      return true;
    };

    buttons.forEach((button, index) => {
      button.addEventListener('click', () => setActive(index, 'smooth', { scrollMode: 'top' }));
    });

    window.addEventListener(
      'resize',
      () => {
        isDesktop = window.matchMedia('(min-width: 992px)').matches;
        syncTrack('auto');
        // Re-apply desired scroll mode if we were waiting for a frame to load.
        const mode = pendingScrollMode[activeIndex];
        if (mode) setScroll(activeIndex, mode);
      },
      { passive: true }
    );

    frames.forEach((frame, index) => {
      if (!frame) return;
      frame.addEventListener(
        'load',
        () => {
          // Ensure the iframe matches the intended scroll position after load.
          const mode = pendingScrollMode[index];
          if (mode) setScroll(index, mode);
          // Ensure the embedded content doesn't show an unwanted initial horizontal scrollbar.
          try {
            const doc = frame.contentDocument;
            if (doc?.documentElement) doc.documentElement.style.overflowX = 'hidden';
          } catch (_err) {}
        },
        { passive: true }
      );
    });

    const maybeTransition = (direction) => {
      if (!isDesktop) return;
      if (!stage.matches(':hover')) return;
      if (window.performance.now() < transitionLock) return;

      if (direction === 'down') {
        if (!moveSlide(1)) return;
      } else {
        if (!moveSlide(-1)) return;
      }

      // Prevent multiple rapid transitions from trackpad momentum.
      transitionLock = window.performance.now() + 520;
    };

    window.addEventListener('message', (event) => {
      const data = event?.data;
      if (!data || data.__selectedWork !== true) return;
      if (data.type !== 'edge') return;

      // Only react to the active iframe.
      const idx = frames.findIndex((f) => f && f.contentWindow === event.source);
      if (idx !== activeIndex) return;

      maybeTransition(data.dir);
    });

    // Initialize.
    setActive(0, 'auto', { scrollMode: 'top' });
  });
});
