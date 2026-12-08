// Every image in the portfolio at a small rendition, with the page it belongs to. Used by the homepage trail
// and the Work canvas. Build-time only: case-study artwork is rendered with getImage.
import { getImage } from 'astro:assets';
import { advenientArt } from './advenient';
import type { CaseArtwork } from './flagships';
import { kotaArt } from './kota';
import artwork from './project-artwork.json';
import type { GalleryArtwork } from './projects';
import { workEntries } from './work';
import { wunderbarArt, wunderbarStudies } from './wunderbar';
import { dreamPosters, kit, mixCovers, y2rCover } from './yanceyancerevolution';

export interface PortfolioImage {
  src: string;
  width: number;
  height: number;
  alt: string;
  href: string;
  title: string;
}

// Gallery artwork already has responsive files: take the smallest candidate at least 420 px wide.
function small(art: GalleryArtwork) {
  const candidates = art.srcset.split(',').map((entry) => {
    const [url, width] = entry.trim().split(/\s+/);
    return { url, width: parseInt(width, 10) || art.width };
  }).sort((a, b) => a.width - b.width);
  return (candidates.find(({ width }) => width >= 420) ?? candidates.at(-1))?.url ?? art.src;
}

function page(slug: string) {
  const entry = workEntries.find((item) => item.slug === slug);
  if (!entry) throw new Error(`No Work entry for ${slug}`);
  return { href: entry.href, title: entry.title };
}

let cache: Promise<PortfolioImage[]> | undefined;

export function allArtwork() {
  cache ??= (async () => {
    const plates = Object.entries(artwork).flatMap(([slug, project]) =>
      project.groups.flatMap((group) => (group.items as GalleryArtwork[]).map((art) => ({ art, ...page(slug) }))));
    const y2r = [y2rCover, ...Object.values(kit), ...mixCovers, ...dreamPosters].map((art) => ({ art, ...page('yanceyancerevolution') }));
    const fromPlates = [...plates, ...y2r].map(({ art, href, title }) => ({
      src: small(art), width: art.width, height: art.height, alt: art.alt, href, title,
    }));

    const cases: [string, { image: ImageMetadata; alt: string }[]][] = [
      ['advenient', Object.values(advenientArt) as CaseArtwork[]],
      ['kota-center-davao', Object.values(kotaArt) as CaseArtwork[]],
      ['wunderbar', [...Object.values(wunderbarArt) as CaseArtwork[], ...wunderbarStudies]],
    ];
    const fromCases = await Promise.all(cases.flatMap(([slug, items]) => items.map(async ({ image, alt }) => ({
      src: (await getImage({ src: image, width: Math.min(480, image.width), format: 'webp' })).src,
      width: image.width, height: image.height, alt, ...page(slug),
    }))));

    const seen = new Set<string>();
    return [...fromPlates, ...fromCases].filter(({ src }) => !seen.has(src) && seen.add(src));
  })();
  return cache;
}
