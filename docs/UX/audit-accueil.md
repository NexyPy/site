# UX audit: home page and docs reader

Who: A developer new to Nexy, or a returning reader looking for one exact answer. They may be on a phone and in a hurry.

Job: Start a project in a few minutes, then find one clear answer without guessing Nexy internal words.

Structure: Promise, primary action, mental model, proof, docs entry. The docs reader starts with a path choice, then a grouped sidebar, one answer per page, and a pager.

States: Empty search, missing docs page, slow phone, long code sample, and no JavaScript.

Cut: Fake social proof, copied Luilka media, feature grids with no reader job, and version links with no target.

## Checks before code

- Every link a reader needs is a real link, not a script.
- The primary action is visible without scrolling on a desktop screen.
- Touch targets are at least 44 px on a phone.
- Contrast meets WCAG AA.
- Icons are SVG and have an accessible name when they carry meaning.
- Motion is reduced when the reader asks for it.
- The page has one `h1`, and headings follow the order of the content.
