# Yancy Tupas · Creative direction


## Gallery redesign (from 21 December 2026)

Chosen concept: **Contact sheet** (`mockups/redesign/3-contact-sheet.html`).
- **Job:** a hiring manager understands who Yancy is, sees the range and the four case studies, and finds the résumé and email within a minute.
- **Colors:** wall `#FFFFFF`, ink `#000000`, quiet `#6B6B6B`, rule `#E4E4E1`, link and focus `#2B3AD6`. The work supplies all other color.
- **Type:** Satoshi only (400, 500, 700, 900, plus italic), sentence case, on a book scale of 13, 15, 18, 24, 36 and 48–72 px.
- **Layout:** one grid of all projects at their true proportions, rows justified to a shared height, with filters by section. A museum-style label sits under each image: title, year and role. Case studies carry a small black square, echoing the LMT mark.
- **Homepage (G1, 21 December 2026):** the wall text (who, what, where, availability, résumé), then the four case studies hung large in two rows on a shared height, then "More work": the other 18 projects as a filterable contact sheet, then contact.
- **Kept from the previous design:** the image viewer, copy email, page transitions (the image carries into its page) and the all-images wall. Night is an option in the header; light is the default.
- **Case studies (G2):** each opens with its title and summary beside an at-a-glance label (year, role, scope and the PDFs to open). The key artwork hangs within the page margins at its own proportions, at most 80% of the screen tall, with its label underneath. The body keeps each case's own arrangement. Credits follow, then the next case hangs as an image with its label, its image carrying into its page.
- **Project pages and Work (G3):** project pages share the case-study opening (title, summary, and an at-a-glance label with year, role and section), then the hung cover and the galleries. The Work page is the full contact sheet of all 22 projects, with case studies marked, filters for every section and the all-images wall. A link to a section (/work/#personal-work) opens with that filter chosen.
- **Hairline:** every piece of work carries a faint 1 px edge inside the image, so artwork with white or black edges still reads as a piece on the wall in either theme.
- **About, 404 and sharing (G4):** About hangs the two-frame portrait beside the wall text and an at-a-glance label (based in, availability, résumé, email, profiles), then experience, education, skills and tools, then the shared contact. The 404 keeps the LMT square as the zero, in black. Link-preview cards are white Gallery cards with the stamp, title, year, role and the hung cover.
- **Sections:** sentence case: Case studies, Freelance work, Professional work, Personal work (previously Misc.).
- **Motion:** native scrolling. Each piece settles once on arrival, and the grid reflows briefly when a filter changes. No smooth scroll, cursor effects, grain or color wash.

## Afterhours (revamp, from 26 November 2026)

Yancy chose this direction from three homepage concepts. The approved references are `mockups/afterhours-v2.html` and `mockups/afterhours-v2-case.html`. It replaces the look and feel of the 20 November direction below. The work, text, credits, artwork proportions, flagship order and information architecture stay the same.

**Idea.** Your portfolio after dark. The night ground lets the artwork glow. The palette comes from Yancy's own YANCEYANCEREVOLUTION kit, so the dark look is part of the brand, not a generic template look.

| Role | Value | Use |
|---|---|---|
| Night (`--color-paper`) | `#0B0712` | Page ground, tinted from the kit purple |
| Night 2 (`--color-surface`) | `#160E20` | Thumbnail backing and quiet surfaces |
| Bone (`--color-ink`) | `#F4F1EC` | Names, headings and text. 17.7:1 on Night |
| Dim (`--color-secondary`) | `#A69EB2` | Captions, years and roles. 7.7:1 on Night |
| Yellow-green (`--color-link`) | `#E7FA60` | Links, focus, selection and the family name. From the kit |
| Purple (`--color-accent`) | `#670DA8` | The statement band and the scrollbar. From the kit. Yellow-green on purple is 8.3:1 |
| Flagship floods | `#09B2B5`, `#CC0000`, `#03256C`, `#670DA8` | Each case's own color on hover, paired with ink that passes AA: Night on teal (7.6:1), white on red (5.2:1) and on navy (12.6:1), and yellow-green on purple (8.3:1) for YANCEYANCEREVOLUTION, the fourth flagship since 26 November 2026 |

**Type.** Bricolage Grotesque, now self-hosted with its width axis. The name, case titles and band are set at 800 weight, 75% width, in capitals with 0.84 leading (`.type-poster`). Headings and labels use Bricolage at normal width. DM Sans stays for reading. Labels are in sentence case: no mono costume, no all-caps eyebrows, and no section numbering.

**The one authored moment.** The LMT square holds still while YANCY and TUPAS part on scroll. On phones, the square glides back to center as the words leave. On 26 November 2026, Yancy removed the flagship images that used to rise between the words: the moment is the name alone, and the case rows follow directly. Everything else stays quiet:
- case rows flood with their brand color on hover
- a preview follows a fine pointer over the rows and the index, and touch shows thumbnails instead
- the statement band drifts and speeds up slightly with scroll velocity, with a pause control

**Case openers.** Each case opens with its key artwork across the full width at its true proportions, never cropped. The night page then rises over it, carrying the title. The opener never fades or tints the artwork.

**Motion and input.** Lenis smooths wheel input only. Touch keeps native momentum, keyboard and history behave natively, and same-page links move focus to their destination. GSAP with ScrollTrigger drives the hero sequence. Under reduced motion, Lenis and the sequence are off, the page shows its final composition, and hover floods become opacity fades.

**Header.** It stays fixed, with the name always present. On wide screens it uses difference blending over the work. It turns solid night when it holds keyboard focus, and on screens narrower than 51.25em.

**Project pages.** The 18 project pages keep their split layout, with the title and summary beside the cover, so the four case studies stay distinct. They share the condensed title and the colored "Next" panel.

**Next panel.** Every case and project ends with the next piece of work as a full-width panel in its own color, using the same paired ink as the homepage floods. Work outside the flagships uses the kit purple.

**Additions (27 November 2026).**
- **Page transitions.** On the homepage, the cursor preview flies into the case opener, and titles morph between the index and the project. Keyboard navigation and reduced motion open pages instantly.
- **Davao time.** The header shows the local time in Davao on wide screens.
- **"View" badge.** A small yellow-green badge rides beside the native pointer over Work index rows and "Next" panels, on fine pointers only.
- **Day mode.** A header toggle switches to a light palette: bone ground, night ink, and kit purple for links, focus and the family name. Each visitor's choice is remembered on their device; Afterhours stays the default. The toggle is hidden below 360 px, where the header has no room.

**Image-trail hero (28 November 2026, chosen by Yancy after trying a flyer wall).**
- **The trail:** moving a mouse or pen across the hero leaves a fading trail of Yancy's work behind the name, one image every 110 px. It cycles through every image in the portfolio, about 120 across the case studies and all 18 projects, in a fresh order each visit.
- **The images:** each is shown whole at a small rendition, never cropped. Only the next few are loaded ahead, and each appears once it has loaded.
- **The name:** at night it uses difference blending, so it stays legible over light and dark artwork.
- **On touch:** an image appears where the visitor taps.
- **On load:** a short four-image flourish hints at the interaction. Nothing loops on its own.
- **On scroll:** the trail fades as the words part around the mark.
- **Reduced motion:** a still hero with no trail.

**Frontend-design pass (8 December 2026).**
- **Closing contact:** the Work index, the four case studies and the 18 project pages now end with a smaller version of the homepage contact: the availability line, the email address, Behance, LinkedIn and the résumé. Before, these pages ended at a "Back to" link with no way to get in touch. The homepage and About already end with contact, and the 404 page leads back to the work, so those three are unchanged.
- **The email address** breaks only at the @ on narrow screens, never mid-word. "Remote-friendly" stays on one line.
- **Case openers** size themselves from the frame's own width. A desktop scrollbar no longer leaves thin strips of the case color above and below artwork that should fill the frame.
- **Project pages** no longer scroll sideways by 8 px at desktop widths.
- **Homepage case rows on desktop** show a still of each case's key artwork above the year and discipline, so the work is visible before any hover. Each still keeps its own proportions. The larger hover preview stays.
- **The purple band** now runs Yancy's seven skills instead of repeating the hero statement.
- **Labels:** the year and detail sit side by side with a space between them, with no middle dot, on case studies and project pages. The Work index no longer adds "Case study" after the year inside the Case Studies section. Project names such as "500D — Selected Social Design" keep their original wording.

**Depth and oomph (8 December 2026, approved by Yancy).**
- **Type that stretches:** Bricolage Grotesque runs from 75% to 100% width. The homepage case names and the next-project panels widen on hover, but only as far as their own line allows. Each title measures itself, so nothing ever overflows.
- **Ink-in:** the homepage case names also ink in on scroll, from weight 300 to 800, as they rise into view.
- **Artwork in the letters (tried and removed the same day):** Yancy preferred the floating preview, which stays on the homepage case rows.
- **A room per case:** as a case study's page rises over its opener, the night takes on up to 16% of the case's color. That's teal for Advenient, red for KOTA, navy for Wünderbar and purple for YANCEYANCEREVOLUTION. Text contrast stays at 4.6:1 or better in night and day.
- **Depth:** on wide screens, larger case-study artwork drifts against the text at two gentle speeds (36 px and 18 px) as the page scrolls. Nothing is cropped, faded or scaled.
- **The LMT square on every next-project panel:** it sits in the panel's top corner, drawn in the panel's ink so the panel color shows through, and turns a quarter on hover.
- **The Work canvas:** "See all 121 images" on the Work index opens a full-screen wall of every image in the portfolio, interleaved across projects.
  - The wall is endless: its 12 columns repeat across, and each column loops over its own height, so there's never an edge.
  - Visitors move around it by dragging with momentum, with the wheel or trackpad, or with the arrow keys.
  - Selecting an image opens its project. Tab moves the wall to each focused image, and Escape closes it.
- **Grain:** a faint film grain sits on the background, behind content and never over the work.
- **Reduced motion:** no ink-in, stretch, drift, turn or momentum. The case color is applied at once.
- **Not yet built:** a sound moment for YANCEYANCEREVOLUTION. It needs a short audio clip from one of Yancy's mixes.

**Gaps and features pass (12 December 2026, requested by Yancy).**
- **Poster wall:** a poster gallery whose originals are narrower than a column (Music Posters, 217–431 px wide) is laid out at one shared height, the shortest original's (325 px). On phones the height also follows the screen. No poster is shown larger than its own file, and each caption keeps to its poster's width.
- **Captions:** the YANCEYANCEREVOLUTION kit captions read "Sonic identity, brand kit page 6" instead of using a middle dot.
- **Copy email address:** every contact block has a button that copies the address and confirms "Copied to your clipboard". It helps visitors whose mailto links open nothing, and it's hidden where the clipboard isn't available.
- **Contact link:** on any page that ends with the contact details (all but the 404 page), the header's Contact link scrolls there instead of leaving the work for About. Without JavaScript it still opens About's contact section.
- **Viewer:** on touch, a horizontal swipe moves to the next or previous artwork. A swipe on zoomed artwork still pans it.
- **Work canvas on phones:** the wall is drawn at 60% size below 640 px wide, so about 14 images show at once instead of one and a half.
- **Search engines:** every page describes Yancy as a Person (role, Davao City, skills, Behance and LinkedIn). Case-study and project pages add the work itself and its breadcrumb: Work, then the section, then the project.
- **Faster pages:** hovering or focusing a page link loads that page in advance, so it opens at once. Links to full-size artwork and PDFs are never preloaded.
- **Header clock:** its slot is held at full width, so the line no longer shifts when the time appears.

**Unslop polish (27 November 2026, approved by Yancy).** A pass with the unslop skill rated the site as light slop and polished it in place:
- **Spacing:** every value sits on the 4 px scale.
- **Accent:** yellow-green is reserved for TUPAS, the band, focus, selection, the current Work category and one action per page. Links and hovers stay bone, with a soft underline.
- **Depth:** no drop shadows on the night ground; only the floating preview keeps a small soft one.
- **Type:** weights 400, 500 and 600, with 800 for the condensed display only. No negative tracking on text that can be small.
- **Copy:** the 404 heading has no period.
- **Motion:** one easing curve, `cubic-bezier(0.22, 1, 0.36, 1)`, shared by CSS and GSAP.
- **Hero:** a shorter pin (145% of the viewport), so the case rows arrive as the words leave.

**Status.** Yancy approved R1 on 26 November 2026. R2–R5 are built and await review: the case studies with openers, the Work index, the project pages, About and a full-site audit. [Revamp audit](mockups/AUDIT-REVAMP.md)

---

## Earlier direction

20 November 2026 · Step 3 proposal for review

**The mark in use** is the organizing idea. Your black LMT initials sit inside their original square beside *Yancy Tupas*. Immediately below, visitors choose among the Advenient playbook, a KOTA event template and Wünderbar stationery. Inside each case, they can trace a decision from the brief to the design it shaped. [Desktop and phone wireframes](PORTFOLIO-WIREFRAMES.pdf)

## Art direction

You confirmed the initials file and equal access to all three flagships. Keep the mark’s proportions, black border and interior space intact. Its left edge aligns with the project images below. The name and project titles share a second left edge. A returning visitor can use Work from the first frame. The alphabetical sequence in the drawings is for review. Public display order is still open. [Confirmed mark](https://drive.google.com/file/d/1DOqXnEnIsjpNqMa0A1FxIClYQeal0LoL/view)

Ross Mason’s introduction showed how a name can remain legible as the work comes into view. Here, the square initials establish that first point of recognition. Grégory Lallé’s index showed why it helps to keep project names in place while an image changes. The Work wireframe applies that principle to KOTA’s template, with its title, year and focus outline still visible alongside it. [Visual research](VISUAL-RESEARCH.md)

Use open margins, flush-left text, thin dividers and square-edged images. In each case, give one application the largest area. A smaller mark, sketch or piece of typography can explain a detail the reader has just seen. Captions name the object. Credits identify who made it. Advenient’s orange caret, KOTA’s red and Wünderbar’s navy and gold belong to their artwork. Keep each original’s proportions and colors, and put any additional mounting space outside it. [Content inventory](CONTENT-INVENTORY.md)

## Typography

**Bricolage Grotesque** gives the full name weight beside the squared initials. Its curved lowercase *y* remains distinct even when the name breaks across two lines. Use the same family at a smaller optical size for links and labels. For the website, set Yancy’s first-person writing in **DM Sans Regular**, following his request for a modern sans serif. The original wireframe PDF shows the earlier Spectral pairing.

| Use | Phone | Wide desktop | Setting |
| --- | --- | --- | --- |
| Full name | 56–76 px, two lines as needed | 108–168 px, one line where it fits | Bricolage 650, optical size 96, normal width. Line height 0.94–0.98, tracking −0.012 to −0.022 em. |
| Page or case title | 48–76 px | 72–116 px | Bricolage 600–650, line height 1.0, tracking around −0.016 em. |
| Group headings and project links | 21–32 px | 26–42 px | Bricolage 600, line height 1.08–1.22. Keep original spelling and capitalization. Long project names wrap in full. |
| Case introduction and prose | Lead 21/29 px, body 18/28 px | Lead 30/39 px, body 20/31 px | DM Sans 400, normal tracking. Keep longer passages to roughly 55–65 characters per line where space allows. |
| Navigation, credits and captions | 14–17 px | 16–21 px | Bricolage 500, small optical size, line height about 1.4. Set credits in sentence case. |

Serve the variable Bricolage Grotesque face and DM Sans Regular locally with their SIL Open Font License notices. Both stacks fall back to Arial and the system sans serif. [Bricolage license](public/licenses/bricolage-grotesque-OFL.txt) · [DM Sans license](public/licenses/dm-sans-OFL.txt)

## Color, grid and spacing

| Role | Value | Use |
| --- | --- | --- |
| Paper | `#F8F6F1` | Primary page and reading background |
| Secondary surface | `#EFEBE4` | Occasional backing around a transparent or white artwork |
| Ink | `#22211F` | Names, headings and main text |
| Secondary text | `#5A5853` | Captions, roles and years |
| Link and focus | `#314AA3` | Underlined inline links, current-category underline and visible focus outline |
| Divider | `#CCC6BE` | Decorative separation between already identifiable rows |

Calculated contrast against Paper is **14.90:1** for Ink, **6.58:1** for Secondary text and **7.37:1** for Link and focus. Against the secondary surface these are **13.54:1**, **5.98:1** and **6.70:1**. Use a 3 px focus outline with clearance. Keep captions on a neutral surface where their contrast is predictable. These values cover the proposed swatches. Keyboard, zoom and responsive behavior need checking in the built site. [W3C contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

| Viewport | Columns | Outer margin | Gutter |
| --- | ---: | --- | ---: |
| 320–599 px | 4 | 16 px at the narrow end, 20 px at 390 px | 12 px |
| 600–1023 px | 8 | 32 px | 20 px |
| 1024 px and wider | 12 | 48–64 px, then center the content | 24 px |

Cap the inner width at 1,312 px. Use 8–16 px between an image and its caption, 24–32 px between related elements and 64–128 px between sections. Give every navigation or project link a touch target of at least 44 × 44 px, allowing the whole row to act as one link. Let short screens scroll naturally. On narrower screens the name wraps, the project register gains thumbnails, and artwork and captions stay in reading order.

## Pages and preliminary layouts

| Destination | Layout and reader action |
| --- | --- |
| **Home** `/` | Show the initials at about 110–136 px on desktop or 64–76 px on phone. Pair them with the full name, verified role and city. Follow with three equal linked rows for Advenient, KOTA Center Davao and Wünderbar. Each has a real application, title and year. *All work* opens the full index. See wireframe 1. |
| **Work** `/work/` | Give *Case Studies* (3), *Freelance Work* (7), *Professional Work* (7) and *Misc.* (4) their own anchors within one index. Visitors can share a section link such as `/work/#professional-work`. On wide screens use three columns of the grid for category links, five for project rows and four for a captioned preview. Below about 1,200 px, move the thumbnail into each row. Phone category links wrap onto two lines as space permits. The list stays usable with a keyboard and with JavaScript off. See wireframe 2. |
| **Project** `/work/{slug}/` | A stable address for each published project. The three flagships carry full narratives. The other 18 can use a short description, role and selected work. Keep *500D — Selected Social Design* under Professional Work with its 16 approved samples. Link back to the relevant index section. |
| **About** `/about/` | Use the existing biography, experience and education, followed by the seven approved skills, five core tools and résumé link. Set the biography in the same reading measure as case prose. |
| **Contact** `/about/#contact` | The global Contact link lands directly on the published email address and verified Behance and LinkedIn profiles. Use ordinary links. The availability statement can wait for confirmation. |

**Flagship page.** In the Advenient example, the title, role, year and existing introduction precede the playbook image. The smaller caret sits beside Yancy’s explanation of the growth brief. Continue into the development of the identity, its applications and the complete credits. Yancy led design and shares identity and application credit with Harriette Haw and Coleen Yuson. KOTA’s case instead needs a clear boundary between Yancy’s templates and later work by the organization. Wünderbar’s menu captions must distinguish Yancy’s layout from the cocktail illustrations. See wireframe 3. [Wireframes](PORTFOLIO-WIREFRAMES.pdf) · [Project sources and credits](CONTENT-INVENTORY.md)

## Motion and input

| Moment | Proposed behavior |
| --- | --- |
| First entrance | Render name, mark, links and artwork immediately. Once per tab, the identity group may settle upward by 4–6 px over 280–340 ms with `cubic-bezier(.2,.75,.25,1)`. Keep the name readable throughout and allow immediate navigation. Repeat visits use the settled composition. |
| Hover or keyboard focus | Underline the project link. On wide screens, update the adjacent preview and caption together with a 140–180 ms ease-out fade. The focus outline appears immediately. Rapid movement always resolves to the latest item. On touch, the first tap opens the project. |
| Scroll | Use native browser scroll. A desktop category rail may stay in view while its index is on screen. Case prose, menus and posters stay still for inspection. |
| Entering or leaving a case | Follow the ordinary link immediately. Where supported, let the selected project title connect the index and case for 220–300 ms. Other content can fade out over 100–140 ms with ease-in. Back should restore the reader’s index position. |
| Reduced motion and fallbacks | Show the final name and mark at first paint. Replace preview fades with immediate changes and use ordinary page navigation. Every title and destination is present in HTML. Keep the native pointer. |

## Technology recommendation

**Use Astro with static output and plain CSS.** A small vanilla JavaScript enhancement can handle desktop preview selection and the once-per-tab entrance. Generate the 21 project routes from a validated collection of approved public fields and assets. Keep the private Drive inventory out of the browser bundle. Pre-render project text, links, credits and image dimensions. Supply responsive image sizes and load images below the fold as needed. This gives every project a direct link and keeps client-side work proportional to the interaction. [Astro components](https://docs.astro.build/en/basics/astro-components/) · [Static and on-demand rendering](https://docs.astro.build/en/guides/on-demand-rendering/) · [Content collections](https://docs.astro.build/en/guides/content-collections/)

| Option | Trade-off for this portfolio |
| --- | --- |
| Next.js / React with Vite | Next.js can export static HTML and offers room for future server features. Those features have little to do here. Vite supports multi-page builds, but a React-first approach needs a routing and pre-rendering plan for independently readable projects. Astro already fits the editorial structure. [Next.js static exports](https://nextjs.org/docs/app/guides/static-exports) · [Vite production builds](https://vite.dev/guide/build.html) |
| Native CSS / View Transitions API | CSS covers focus, fades and the small entrance. A cross-document transition is an optional enhancement for same-origin pages that both opt in. Standard links remain the underlying navigation. [Cross-document transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document) · [Reduced-motion preference](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) |
| GSAP / Lenis / WebGL | GSAP would earn a place if a later approved sequence needed timeline control. Lenis adds a scrolling layer to maintain, and WebGL adds rendering, loading and fallback work. The existing photographs, vectors and short transitions can carry this direction with native scrolling and ordinary images. [GSAP timelines](https://gsap.com/docs/v3/GSAP/Timeline/) · [Lenis](https://github.com/darkroomengineering/lenis) · [WebGL specification](https://registry.khronos.org/webgl/specs/latest/1.0/) |

## Approval for the foundation

The confirmed choices are the **name with the selected initials** and **a choice among all three flagships**. For Milestone 4.1, the proposed approval covers the type pair, neutral palette and blue interaction color, responsive grid, single Work index, Contact on About, static Astro foundation and native scrolling. The timed effects are targets for later interaction review. The three sheets show the proposed compositions. Public flagship order is a separate editorial decision before the homepage is built.

## Motion refinement in Milestone 4.6

Yancy requested smooth scrolling, transitions and motion across the portfolio. The selected project title carries from the index or the preceding project into its heading. Section links and stepped mouse wheels ease to their destination. Typography settles first and artwork rises a short distance as it enters view. Choosing an image brings it into a full-screen viewer with its caption. The signed homepage entrance retains its original timing. Touch and trackpad momentum, immediate keyboard access and reduced motion remain part of the approved direction.

## Final motion treatment for review

The square initials hold their place while solid ink meets an outline of Yancy’s name. The two words fill from opposite edges and meet their baselines in 730 ms. In Work, the edge of the outgoing print follows the visitor’s direction through the list. Its caption stays in place as the image proportions change.

Where the index and case show the same artwork, the visible cover travels into the case with its title. Wünderbar carries the title between its stationery preview and menu-led opening. Opening an artwork expands the selected print from its own position, with its full-resolution file loading during the move. Reduced motion shows the finished composition and direct state changes.
