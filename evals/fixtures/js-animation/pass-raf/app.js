const card = document.querySelector('.card');
if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  card.style.opacity = '1';
} else {
  let start = null;
  const step = (ts) => {
    if (start === null) start = ts;
    const p = Math.min((ts - start) / 400, 1);
    card.style.opacity = String(p);
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
