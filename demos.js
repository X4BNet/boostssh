// Posters and walkthroughs remain usable without JavaScript.
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const players = document.querySelectorAll('video');

for (const video of players) {
  let visible = false;
  let manualPause = false;
  let automaticPauses = 0;

  function pause() {
    if (!video.paused) {
      automaticPauses++;
      video.pause();
    }
  }

  function update() {
    if (!visible || document.hidden) {
      pause();
      return;
    }

    if (!video.error && video.paused && !manualPause && !reducedMotion.matches) {
      // The browser may require an explicit tap. Native controls stay available.
      video.play().catch(() => {});
    }
  }

  video.addEventListener('error', () => {
    video.controls = false;
  });
  video.addEventListener('pause', () => {
    if (automaticPauses) automaticPauses--;
    else manualPause = true;
  });
  video.addEventListener('play', () => {
    manualPause = false;
    if (!visible || document.hidden) pause();
  });
  document.addEventListener('visibilitychange', update);
  reducedMotion.addEventListener('change', () => {
    if (reducedMotion.matches) pause();
    else update();
  });
  const observer = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    update();
  });
  observer.observe(video);
}
