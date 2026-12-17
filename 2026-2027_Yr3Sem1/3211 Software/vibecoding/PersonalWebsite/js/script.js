/* ==========================================================================
   Personal Website — small, dependency-free JavaScript
   Each section below is independent and safe to read on its own.
   ========================================================================== */

/* --------------------------------------------------------------------------
   1. Footer year
   Keeps the copyright year current without editing the HTML every January.
   -------------------------------------------------------------------------- */
const yearElement = document.getElementById('year');

if (yearElement) {
  yearElement.textContent = new Date().getFullYear();
}

/* --------------------------------------------------------------------------
   2. Mobile navigation
   Opens and closes the menu on small screens and keeps ARIA state in sync.
   -------------------------------------------------------------------------- */
const navToggle = document.querySelector('.nav-toggle');
const primaryNav = document.getElementById('primary-nav');

function setMenu(open) {
  if (!navToggle || !primaryNav) return;

  primaryNav.classList.toggle('is-open', open);
  navToggle.setAttribute('aria-expanded', String(open));
  navToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
}

if (navToggle && primaryNav) {
  navToggle.addEventListener('click', () => {
    const isOpen = navToggle.getAttribute('aria-expanded') === 'true';
    setMenu(!isOpen);
  });

  // Close the menu after choosing a section.
  primaryNav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => setMenu(false));
  });

  // Escape closes the menu and returns focus to the toggle button.
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navToggle.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      navToggle.focus();
    }
  });

  // If the window is resized to desktop width, reset the mobile menu state.
  const desktopQuery = window.matchMedia('(min-width: 768px)');
  desktopQuery.addEventListener('change', (event) => {
    if (event.matches) setMenu(false);
  });
}

/* --------------------------------------------------------------------------
   3. Highlight the navigation link for the section currently on screen.
   Uses IntersectionObserver so there is no scroll-event work.
   -------------------------------------------------------------------------- */
const sections = document.querySelectorAll(
  '#home, #about, #experience, #projects, #skills, #contact'
);
const navLinks = document.querySelectorAll('#primary-nav a');

if ('IntersectionObserver' in window && sections.length && navLinks.length) {
  const navObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;

        navLinks.forEach((link) => {
          if (link.getAttribute('href') === `#${entry.target.id}`) {
            link.setAttribute('aria-current', 'location');
          } else {
            link.removeAttribute('aria-current');
          }
        });
      });
    },
    { rootMargin: '-40% 0px -55% 0px' }
  );

  sections.forEach((section) => navObserver.observe(section));
}

/* --------------------------------------------------------------------------
   4. Reveal project cards as they scroll into view.
   If the visitor prefers reduced motion (or the browser is too old),
   everything is shown immediately instead.
   -------------------------------------------------------------------------- */
const revealElements = document.querySelectorAll('.reveal');
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (!('IntersectionObserver' in window) || prefersReducedMotion) {
  revealElements.forEach((element) => element.classList.add('is-visible'));
} else {
  const revealObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;

        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.15 }
  );

  revealElements.forEach((element) => revealObserver.observe(element));
}
