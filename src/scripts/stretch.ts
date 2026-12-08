// Display titles are set at the narrowest width of Bricolage Grotesque (75%). On hover they widen toward 100%,
// but only as far as their own line allows: each title measures itself at both widths and stores the widest
// stretch that still fits, as --stretch-max. Elements opt in with [data-stretch]; they must be block-level.

const MIN = 75;
const MAX = 100;

function textWidth(element: HTMLElement) {
  const range = document.createRange();
  range.selectNodeContents(element);
  return range.getBoundingClientRect().width;
}

function measure(element: HTMLElement) {
  // Hover shifts the title sideways by up to 1.75rem, so that space is kept free as well.
  const shift = Math.min(28, Math.max(12, innerWidth * 0.016));
  // [data-stretch-avoid] names something beside the title, such as the panel mark, that it must not reach.
  const avoid = element.dataset.stretchAvoid ? element.parentElement?.querySelector<HTMLElement>(element.dataset.stretchAvoid) : null;
  const available = element.clientWidth - shift - 24 - (avoid ? avoid.offsetWidth + 24 : 0);
  const saved = element.style.cssText;
  element.style.transition = 'none';
  element.style.fontStretch = `${MIN}%`;
  element.style.fontWeight = '800';
  const narrow = textWidth(element);
  element.style.fontStretch = `${MAX}%`;
  const wide = textWidth(element);
  element.style.cssText = saved;
  const fit = narrow >= available || wide <= narrow ? MIN : MIN + ((available - narrow) / (wide - narrow)) * (MAX - MIN);
  element.style.setProperty('--stretch-max', `${Math.max(MIN, Math.min(MAX, fit)).toFixed(1)}%`);
}

export function fitStretch(root: ParentNode = document) {
  const elements = [...root.querySelectorAll<HTMLElement>('[data-stretch]')];
  if (!elements.length) return;
  const run = () => elements.forEach(measure);
  document.fonts.ready.then(run);
  // Only a change of width can change the fit.
  let frame = 0;
  let width = innerWidth;
  addEventListener('resize', () => {
    if (innerWidth === width) return;
    width = innerWidth;
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(run);
  }, { passive: true });
}
