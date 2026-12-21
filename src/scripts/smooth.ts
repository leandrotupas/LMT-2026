// Native scrolling throughout the Gallery. Wheel, trackpad, touch and keyboard all keep the browser's own
// behavior; in-page jumps glide unless the visitor prefers reduced motion.
const reduced = matchMedia('(prefers-reduced-motion: reduce)');

/** Kept for callers from the previous design; there is no custom scroll engine any more. */
export function smoothScroller(): null {
  return null;
}

/** Scroll to an in-page target, then move keyboard focus there so the next Tab continues from it. */
export function scrollToTarget(target: HTMLElement, { immediate = false } = {}) {
  target.scrollIntoView({ block: 'start', behavior: immediate || reduced.matches ? 'instant' : 'smooth' });
  if (!target.matches('a, button, input, select, textarea, [tabindex]')) target.setAttribute('tabindex', '-1');
  target.focus({ preventScroll: true });
}

/** The site's one easing curve, cubic-bezier(0.22, 1, 0.36, 1), for scripted motion. */
export function easeOut(t: number) {
  if (t <= 0 || t >= 1) return t;
  const [x1, y1, x2, y2] = [0.22, 1, 0.36, 1];
  const bez = (a: number, b: number, s: number) => 3 * a * s * (1 - s) ** 2 + 3 * b * s * s * (1 - s) + s ** 3;
  let lo = 0, hi = 1, s = t;
  for (let i = 0; i < 24; i++) { s = (lo + hi) / 2; if (bez(x1, x2, s) < t) lo = s; else hi = s; }
  return bez(y1, y2, s);
}
