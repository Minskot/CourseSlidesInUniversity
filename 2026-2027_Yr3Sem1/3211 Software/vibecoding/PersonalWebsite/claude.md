# PersonalWebsite — Project Notes

A one-page portfolio for **Peihang Wu (吴沛航)**, a B.Sc. Computer Science
student at The Hong Kong Polytechnic University (Class of 2028). Content was
condensed from the earlier academic site `https://minskot.github.io/`.

Stack constraints: plain HTML/CSS/JS only — no frameworks, no npm, no build
step, no CDNs or web fonts. It must work offline from `file://`.

## Structure

- `index.html` — all content. One `<h1>`; skip link; labeled nav; sections
  `#home`, `#about`, `#experience`, `#projects`, `#skills`, `#contact`
- `css/styles.css` — design tokens in `:root` (warm neutrals, accent `#2563eb`);
  mobile-first; breakpoints at 768px (nav switch) and 960px (hero / about split)
- `js/script.js` — vanilla and deferred; footer year, mobile nav,
  IntersectionObserver active link + reveal animations
- `assets/favicon.svg` — "PW" monogram
- `assets/avatar.jpg` — avatar image from the previous site

## Conventions

- Keep paths relative and lowercase (GitHub Pages is case-sensitive).
- Behavior that depends on JavaScript is gated behind the `.js` class added in
  `<head>`, so content stays visible if JS fails.
- Respect `prefers-reduced-motion`; keep `:focus-visible` outlines.
- Use `<a>` styled as buttons only for navigation; a real `<button>` for actions.
- Keep the Chinese name marked with `lang="zh-Hans"`.

## Facts to keep current

GPA 3.3/4.3; Class of 2028; IGI Global book chapter (2026); project metrics
(7 docs / 22 slides / 12.4M params / ~1e-6 error; MAE 1.228 °C, R² 0.957,
26.3%; 80k entries/s, zero loss); emails, GitHub (`Minskot`), Xiaohongshu.

Project case-study links point to `minskot.github.io` pages. If that site is
retired, update those URLs.

## Testing

Open `index.html` directly, or run `python -m http.server 8000`. Check at
~400px width, keyboard-only navigation, `Escape` closing the mobile menu,
active-nav highlighting across all six sections, and an empty console.
