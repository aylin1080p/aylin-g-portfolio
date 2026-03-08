document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-selected-work-root]').forEach((root) => {
    const track = root.querySelector('[data-selected-work-track]');
    const buttons = [...root.querySelectorAll('[data-selected-work-trigger]')];
    const slides = [...root.querySelectorAll('[data-selected-work-slide]')];
    if (!track || !buttons.length || !slides.length) return;

    let activeIndex = 0;
    let ticking = false;

    const setActive = (index) => {
      activeIndex = index;
      buttons.forEach((button, buttonIndex) => {
        const active = buttonIndex === index;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
    };

    const scrollToIndex = (index) => {
      const slide = slides[index];
      if (!slide) return;
      track.scrollTo({ left: slide.offsetLeft, behavior: 'smooth' });
      setActive(index);
    };

    buttons.forEach((button, index) => {
      button.addEventListener('click', () => scrollToIndex(index));
    });

    track.addEventListener(
      'scroll',
      () => {
        if (ticking) return;
        ticking = true;
        requestAnimationFrame(() => {
          const center = track.scrollLeft + track.clientWidth / 2;
          let closestIndex = 0;
          let closestDistance = Infinity;
          slides.forEach((slide, index) => {
            const slideCenter = slide.offsetLeft + slide.clientWidth / 2;
            const distance = Math.abs(center - slideCenter);
            if (distance < closestDistance) {
              closestDistance = distance;
              closestIndex = index;
            }
          });
          if (closestIndex !== activeIndex) setActive(closestIndex);
          ticking = false;
        });
      },
      { passive: true }
    );

    track.addEventListener(
      'wheel',
      (event) => {
        if (Math.abs(event.deltaY) <= Math.abs(event.deltaX)) return;
        event.preventDefault();
        track.scrollLeft += event.deltaY;
      },
      { passive: false }
    );

    setActive(0);
  });
});