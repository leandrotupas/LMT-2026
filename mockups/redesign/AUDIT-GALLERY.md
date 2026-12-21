# Gallery redesign: final audit (G4, 21 December 2026)

| Check | Result |
|---|---|
| Type check and build | 0 errors, 0 warnings, 0 hints; 26 pages |
| Accessibility crawl, light | 25 pages: one `h1` each, no skipped headings, alt text and dimensions on content images, named links and buttons, skip link first in tab order. One false alarm on `/` and `/work/`: the checker treats a pure black background as transparent, so it misreads the selected filter (white on black, 21:1) |
| Accessibility crawl, night | 25 pages, no flags |
| Sideways scroll | None at 320 and 390 px on any page |
| Layout shift | 0 on every page measured at 1440, 1024 and 390 px (the filters now show from first paint, so the Work sheet no longer shifts by 44 px) |
| Largest paint (local) | 48–88 ms |
| Image weight before scrolling | Desktop homepage 1.75 MB → 0.65 MB, after adding the existing 480 px covers to the grid's sources |
| Reduced motion | No errors; no settle, glide or reflow animation |
| Night mode | Persists across pages and applies before first paint |
| Page transitions | Grid and case images carry into their pages; titles carry between cases |
| Viewer, copy email, all-images wall, filters, section links | Working |

## Cleaned up

- Removed GSAP, Lenis, the cursor badge, the hero trail, the band, the stretch script, the old Work index script and the Bricolage, DM Sans and Spectral fonts with their licence files.
- Link-preview cards (`public/images/share/`) are regenerated in the Gallery style with `mockups/redesign/share-cards.js`.

## Open

- Satoshi arrived without a licence file. Fontshare distributes it free for web use; Yancy should confirm the copy came from Fontshare.
- A YANCEYANCEREVOLUTION sound moment still waits for an audio clip.
