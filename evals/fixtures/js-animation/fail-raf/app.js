const card = document.querySelector('.card');
let start = null;
function step(ts) {
  if (start === null) start = ts;
  const p = Math.min((ts - start) / 400, 1);
  card.style.opacity = String(p);
  card.style.transform = `translateY(${(1 - p) * 16}px)`;
  if (p < 1) requestAnimationFrame(step);
}
requestAnimationFrame(step);
