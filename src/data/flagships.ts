// The index artwork comes from the PORTFOLIO 2026 master.
export interface CaseArtwork {
  image: ImageMetadata;
  alt: string;
  caption: string;
}

export const flagships = [
  {
    slug: 'advenient',
    /** The brand's own colour: the case marker fills with it on hover. */
    brand: '#08b3b3',
    sharesCover: false,
    href: '/work/advenient/',
    format: 'case',
    title: 'Advenient',
    year: 2024,
    discipline: 'Identity and print',
    applicationCaption: 'Primary logo on Verdigris',
    applicationAlt: 'The orange caret symbol beside the white advenient wordmark on teal.',
    width: 840,
    height: 472,
    largestRendition: 840,
    identityColor: '#09b2b5',
    // Ink on the color flood, paired for WCAG AA.
    identityInk: '#0b0712',
  },
  {
    slug: 'kota-center-davao',
    /** The brand's own colour: the case marker fills with it on hover. */
    brand: '#cc0000',
    sharesCover: false,
    href: '/work/kota-center-davao/',
    format: 'case',
    title: 'KOTA Center Davao',
    year: 2024,
    discipline: 'Identity and social templates',
    applicationCaption: 'The K symbol on red',
    applicationAlt: 'The white two-part K symbol centered on red.',
    width: 840,
    height: 472,
    largestRendition: 840,
    identityColor: '#cc0000',
    identityInk: '#ffffff',
  },
  {
    slug: 'wunderbar',
    /** The brand's own colour: the case marker fills with it on hover. */
    brand: '#03256c',
    sharesCover: false,
    href: '/work/wunderbar/',
    format: 'case',
    title: 'Wünderbar',
    year: 2025,
    discipline: 'Identity and menus',
    applicationCaption: 'Wordmark on navy',
    applicationAlt: 'The white blackletter Wünderbar wordmark under a gold bar spoon, with DVO, MMXXV and PH in gold, on navy.',
    width: 820,
    height: 360,
    largestRendition: 820,
    identityColor: '#03256c',
    identityInk: '#ffffff',
  },
  {
    // Promoted from Freelance Work to the fourth flagship on 26 November 2026.
    slug: 'yanceyancerevolution',
    /** The brand's own colour: the case marker fills with it on hover. */
    brand: '#670ca8',
    sharesCover: true,
    href: '/work/yanceyancerevolution/',
    format: 'case',
    title: 'YANCEYANCEREVOLUTION',
    titleParts: ['YANCE', 'YANCE', 'REVOLUTION'],
    year: 2026,
    discipline: 'DJ identity',
    applicationCaption: 'Brand kit cover',
    applicationAlt: 'The purple y2r mark fills the right side of a yellow-green cover, with the lowercase wordmark on the left.',
    width: 809,
    height: 633,
    largestRendition: 809,
    identityColor: '#670da8',
    identityInk: '#e7fa60',
  },
] as const;

export const [advenientProject, kotaProject, wunderbarProject] = flagships;

export interface CaseStudy {
  slug: string;
  introduction: string;
  role: string;
  credits: { role: string; people: string }[];
  documents: { label: string; href: string; pages: number }[];
}
