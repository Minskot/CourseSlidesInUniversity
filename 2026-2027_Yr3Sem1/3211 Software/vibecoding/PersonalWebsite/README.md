# Peihang Wu — Personal Portfolio

A single-page personal portfolio for **Peihang Wu (吴沛航)**, a B.Sc. Computer Science student at The Hong Kong Polytechnic University. It is built with plain **HTML, CSS, and JavaScript** — no framework, no package manager, no build step, and no network dependencies.

The page is a condensed, dependency-free version of the earlier academic site at [minskot.github.io](https://minskot.github.io/). Personal details, projects, and links were transcribed from that site; the older site remains the place to read the full case studies.

---

## Features

- Identity hero with avatar, degree, location, class year, GPA, and a "currently" status
- About section with a quick-facts card, research interests, and three focus areas
- Experience and education timeline: PolyU degree and coursework, research internship, student association, and an IGI Global book chapter
- Three featured projects with real metrics and links to case studies and source code
- Five grouped skill categories: languages, systems, data/ML, databases/web, and tooling
- Contact section with university email, personal email, GitHub, and Xiaohongshu
- Sticky responsive navigation with a mobile hamburger menu and active-section highlighting
- Accessible markup: skip link, semantic landmarks, focus styles, ARIA state, reduced-motion support
- Zero dependencies and full offline support (external links are ordinary hyperlinks)

---

## Project Structure

```text
PersonalWebsite/
├── index.html          # All page content and structure
├── css/
│   └── styles.css      # Design tokens, layout, timeline, cards, responsive rules
├── js/
│   └── script.js       # Mobile menu, active nav link, reveal animations, footer year
├── assets/
│   ├── favicon.svg     # "PW" monogram browser-tab icon
│   └── avatar.jpg      # Avatar illustration carried over from the previous site
├── README.md           # This file
└── claude.md           # Short project notes for AI assistants
```

All paths are relative and lowercase. This matters later: GitHub Pages runs on Linux, which is case-sensitive (unlike Windows).

---

## View the Website Locally

**Option A — open the file directly (easiest).**

Double-click `index.html`, or right-click it and choose **Open with → your browser**.

**Option B — run a local web server (optional, closer to production).**

From the project folder in a terminal:

```powershell
python -m http.server 8000
```

Then visit <http://localhost:8000> and press `Ctrl+C` to stop the server. Python is already installed on this computer. No npm or Node.js is required.

**Option C — VS Code Live Server (optional).**

Install the **Live Server** extension in VS Code, right-click `index.html`, and choose **Open with Live Server**. It reloads the page automatically when you save changes.

---

## Customize Your Content

| What to change | Where to change it |
| --- | --- |
| Page title / search description | `<title>` and `<meta name="description">` in `index.html` |
| Name, tagline, status | Hero section (`#home`) in `index.html` |
| About text and interests | `#about` in `index.html` |
| Quick facts (degree, GPA, publication) | The `<aside class="facts-card">` in `#about` |
| "What I work on" cards | `.threads-grid` in `#about` |
| Experience and education | `.timeline` in `#experience` (copy one `<li class="timeline-item">`) |
| Projects | `.projects-grid` in `#projects` (copy one `<article class="project-card">`) |
| Project metrics | The `<dl class="project-metrics">` inside a project card |
| Skills | `.skill-groups` in `#skills` |
| Contact details | `.contact-list` in `#contact` |
| Avatar | Replace `assets/avatar.jpg` (keep it square, e.g. 600×600) and update the `alt` text |
| Favicon monogram | `assets/favicon.svg` (currently "PW") |
| Accent color and neutrals | `:root` variables at the top of `css/styles.css` |

**Adding a project.** Copy a complete `<article class="project-card">...</article>` block, paste it inside `.projects-grid`, and edit its meta line, title, description, metrics, tags, and links. The grid adjusts automatically.

**Adding a timeline entry.** Copy one `<li class="timeline-item">...</li>` inside `.timeline` and update the dates, title, organisation, bullets, and tags.

**Changing the accent color.** Edit `--color-accent` and `--color-accent-hover` in `:root`, then adjust `--color-accent-soft` to a pale tint of the same hue.

**Keeping facts current.** Dates, GPA, project metrics, and the publication are hard-coded as of **23 November 2026**. Update them here and on the older site if they change.

---

## Where the Content Came From

On **23 November 2026** the placeholder content was replaced with details from the public previous site, [minskot.github.io](https://minskot.github.io/):

- **Identity:** Peihang Wu (吴沛航), B.Sc. Computer Science, The Hong Kong Polytechnic University, Class of 2028, Hong Kong SAR
- **Profile:** systems, data, and machine learning; interests in systems reliability, time-series forecasting, diffusion models, and technical writing
- **Experience:** research internship at Xinchuang Haihe Laboratory (Jun–Aug 2026); Assistant Secretary of Information, China Mainland Student Association (Oct 2024–May 2025)
- **Publication:** IGI Global book chapter on real-time sensor aggregation (2026)
- **Projects:** Diffusion Models Study Pack, Temperature Forecasting, and Distributed Sensor Data Aggregation Platform
- **Contact:** PolyU email, personal email, GitHub (`Minskot`), and Xiaohongshu

The case-study and "all projects" links point to pages on the older site. If that site is retired, update those URLs.

---

## Deploying Later

### GitHub Pages (free)

1. Create a new repository on GitHub.
2. Upload or push all project files to the repository (keep the folder structure).
3. In the repository, go to **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**, select `main`, and set the folder to **/ (root)**. Save.
5. Wait 1–2 minutes. Your site appears at `https://<username>.github.io/<repo>/`.

No build step is needed because the site is plain HTML, CSS, and JavaScript.

### Netlify (free)

- **Drag and drop:** open <https://app.netlify.com/drop> and drag the whole `PersonalWebsite` folder onto the page.
- **From GitHub:** choose **Add new site → Import an existing project**, connect the repository, leave the build command empty, and set the publish directory to `.` (the project root).

You receive a free subdomain such as `your-site.netlify.app`; a custom domain is optional.

### Deployment tips

- Keep every file and folder name lowercase and reference paths exactly.
- After deploying, click through every section and project link on the live site.
- For a custom domain on GitHub Pages, add a `CNAME` file containing your domain; on Netlify, configure it in **Domain management**.

---

## Accessibility

- Semantic landmarks: `header`, labeled `nav`, `main`, and `footer`
- One `<h1>` and a logical heading order
- A "Skip to main content" link that appears when tabbing
- All interactive elements reachable and operable by keyboard
- Visible `:focus-visible` outlines
- The mobile menu button reports `aria-expanded` and closes with `Escape`
- `prefers-reduced-motion` disables animations and smooth scrolling
- Decorative arrows are hidden from assistive technology with `aria-hidden`
- The Chinese name is marked with `lang="zh-Hans"`

To test: navigate using only `Tab`, `Shift+Tab`, `Enter`, and `Escape`, and check the page at ~400px width in your browser's device mode.

---

## Summary of Changes

### Current file summary

| File | Status | Description |
| --- | --- | --- |
| `index.html` | Created, then updated | Single-page portfolio with six sections: Home, About, Experience, Projects, Skills, Contact. Includes real biography, quick facts, timeline, three project case cards with metrics, grouped skills, contact links, and accessible markup. |
| `css/styles.css` | Created, then updated | Design tokens and all styling: warm neutral palette, blue accent, sticky header, mobile menu, hero, facts card, focus threads, timeline, project cards and metric grids, skill groups, contact list, focus styles, reveal animations, reduced-motion support, and responsive breakpoints. |
| `js/script.js` | Created, then updated | Vanilla JavaScript for the footer year, mobile menu with ARIA state, active-section navigation highlighting across six sections, and scroll-reveal animations. |
| `assets/favicon.svg` | Created, then updated | Monogram favicon, changed from "YN" to "PW". |
| `assets/avatar.jpg` | Added | Avatar illustration carried over from the previous site, replacing the initial SVG placeholder. |
| `README.md` | Created, then updated | Documentation: overview, features, structure, local viewing, customization, content provenance, deployment, accessibility, and this change summary. |
| `claude.md` | Updated | Project context for future AI sessions: stack constraints, section layout, conventions, content sources, and testing steps. |
| `assets/avatar.svg` | Removed | No longer used once the real avatar image was added. |

### What changed in the content and polish update (23 November 2026)

- Replaced all placeholder identity copy with Peihang Wu's real name, Chinese name, degree, location, class year, GPA, and current study status.
- Added a quick-facts card, research-interest tags, and three "What I work on" cards to the About section.
- Added an Experience & Education timeline with the PolyU degree and coursework grades, the Xinchuang Haihe Laboratory internship, the student-association role, and the IGI Global book chapter.
- Replaced the three sample projects with the real featured projects, including their headline metrics and links to case studies and source repositories.
- Replaced the single flat skill list with five evidence-backed groups: Languages, Systems, Data & ML, Databases & Web, and Tooling.
- Replaced placeholder contact details with the PolyU email, personal email, GitHub profile, and Xiaohongshu profile.
- Switched the avatar from an SVG placeholder to `assets/avatar.jpg` and changed the favicon monogram to "PW".
- Restyled the site toward the previous site's editorial look: warm neutral surfaces, thin borders, mono labels, section numbering, and a results-oriented project layout — while keeping the plain HTML/CSS/JS architecture.
- Extended the navigation and active-section script to cover the two new sections (Experience and Skills).
- Updated this README and `claude.md` to document the new content and its source.

**What was built, in one paragraph.** A zero-dependency, offline-ready one-page portfolio for Peihang Wu, rebuilt from the richer Next.js academic site into plain HTML, CSS, and JavaScript. It presents a systems-and-ML student's identity, background, experience, publication, three measured projects, grouped technical skills, and contact channels in a clean editorial layout. It opens by double-clicking `index.html`, needs no installation, and can be published for free later.

---

## Notes and Next Steps

- Decide whether this page should eventually replace the older Next.js site or remain a lightweight summary. If it replaces it, port the case-study pages or point project links somewhere new.
- Keep the hard-coded facts (dates, GPA, metrics, publication) in sync with reality.
- Consider adding a downloadable résumé link in the hero or contact section later.
- If you ever convert the scripts to ES modules (`type="module"`), the site will need a local web server; the current plain script works from `file://`.
