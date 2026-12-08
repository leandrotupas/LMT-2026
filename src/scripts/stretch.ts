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
  // Measured on one line: a title that wraps at full width would otherwise look narrower than it is.
  element.style.whiteSpace = 'nowrap';
  const widthAt = (stretch: number) => { element.style.fontStretch = `${stretch}%`; return textWidth(element); };
  // The width axis doesn't widen letters in a straight line, so find the widest stretch that fits by halving.
  let fit = MIN;
  if (widthAt(MIN) < available) {
    if (widthAt(MAX) <= available) fit = MAX;
    else {
      let low = MIN, high = MAX;
      for (let step = 0; step < 7; step++) {
        const middle = (low + high) / 2;
        if (widthAt(middle) <= available) low = middle; else high = middle;
      }
      fit = low;
    }
  }
  element.style.cssText = saved;
  element.style.setProperty('--stretch-max', `${Math.floor(Math.max(MIN, Math.min(MAX, fit)) * 10) / 10}%`);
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
