document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-selected-work-root]').forEach((root) => {
    const track = root.querySelector('[data-selected-work-track]');
    const buttons = [...root.querySelectorAll('[data-selected-work-trigger]')];
    const slides = [...root.querySelectorAll('[data-selected-work-slide]')];
    if (!track || !buttons.length || !slides.length) return;

    let activeIndex = 0;

    const syncTrack = (behavior = 'auto') => {
      track.scrollTo({ left: activeIndex * track.clientWidth, behavior });
    };

    const setActive = (index, behavior = 'smooth') => {
      activeIndex = Math.max(0, Math.min(index, slides.length - 1));
      buttons.forEach((button, buttonIndex) => {
        const active = buttonIndex === activeIndex;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      syncTrack(behavior);
    };

    buttons.forEach((button, index) => {
      button.addEventListener('click', () => setActive(index, 'smooth'));
    });

    window.addEventListener(
      'resize',
      () => {
        syncTrack('auto');
      },
      { passive: true }
    );

    // Initialize.
    setActive(0, 'auto');
  });
});
