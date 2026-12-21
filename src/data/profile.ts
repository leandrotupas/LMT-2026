// Public wording verified against PORTFOLIO 2026 and the approved content inventory.
export const profile = {
  name: 'Yancy Tupas',
  role: 'Graphic & Brand Designer',
  location: 'Davao City, Philippines',
  statement: 'I like making things that feel intentional, expressive, and unmistakably themselves.',
  introduction: 'I’m a brand and graphic designer based in Davao, Philippines. I build identities, shape stories and give everyday communication a clear point of view.',
  aboutHeading: 'A little more Yancy.',
  experience: [
    {
      organization: 'Independent',
      role: 'Freelance Brand & Graphic Designer',
      period: '2021–Present',
      note: 'I led the Advenient rebrand and created the KOTA Center Davao identity, which successive teams still use and adapt. I also redesigned a local architect’s logo, LinkedIn visuals and business cards.',
      projectSlugs: ['advenient', 'kota-center-davao'],
    },
    {
      organization: 'Design.com',
      role: 'In-House Designer',
      period: 'Apr 2025 – Oct 2026',
      note: 'Working remotely for an Australian company, I produced more than 5,000 logos, social graphics, brochures and posters for over 100 small businesses, managing each request from brief to final revisions.',
      projectSlugs: [],
    },
    {
      organization: 'Brickroad Studios',
      role: 'Freelance Graphic Designer (Contract)',
      period: 'Dec 2024 – Jun 2026',
      note: 'I took Wünderbar from more than 21 logo explorations to its final mark, style guide, posts, menus and wedding menus. For the UXPH Roadshow I designed over 30 brand and marketing pieces with the team’s illustrator, including palettes for Manila, Cebu and Davao. I also designed more than 30 social assets for the studio’s own channels.',
      projectSlugs: ['wunderbar', 'uxph'],
    },
    {
      organization: 'SUM Digital',
      role: 'Graphic Design Intern',
      period: 'Jul 2024 – Dec 2024',
      note: 'Working remotely for a Dutch agency, I designed more than 100 assets, from social graphics and ads to brochures, playbooks and presentation decks, and contributed to brand identity projects.',
      projectSlugs: ['doorless', 'move-to-happiness'],
    },
  ],
  education: {
    degree: 'Bachelor of Science in Computer Science',
    institution: 'Ateneo de Davao University',
    period: '2020–2024',
    note: 'A consistent Dean’s and President’s Lister. With the SAMAHAN Creative Team I went from graphic designer to deputy director (2021–2024), leading teams on branding and social content for university-wide events such as Ateneo Intramurals and Ateneo Fiesta.',
  },
  skills: ['Graphic Design', 'Brand Design', 'Visual Communication', 'Creative Thinking', 'Art Direction', 'Typography', 'Visual Storytelling'],
  tools: ['Adobe Illustrator', 'Adobe Photoshop', 'Adobe InDesign', 'Adobe Premiere Pro', 'Figma', 'Canva'],
  resume: { href: '/portfolio/yancy-tupas-resume.pdf', pages: 1 },
  availability: 'Open to full-time, freelance and contract work. Remote-friendly.',
  email: 'tupas.leandro.lt@gmail.com',
  socialProfiles: [
    { name: 'Behance', url: 'https://www.behance.net/leandrotupas' },
    { name: 'LinkedIn', url: 'https://www.linkedin.com/in/lmbtupas/' },
  ],
} as const;
