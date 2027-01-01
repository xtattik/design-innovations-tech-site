// Learn pages: each main heading opens and closes its own section, so the page isn't one long scroll.
// The pages themselves don't change. Without JavaScript, everything is open.
(() => {
  const article = document.querySelector('.md-content article');
  if (!article || !/\/learn\/[^/]+\/?(index\.html)?$/.test(location.pathname)) return;
  const sections = [...article.querySelectorAll(':scope > h2[id]')].map(h2 => {
    const body = document.createElement('div');
    body.className = 'fold-body';
    body.id = `${h2.id}-section`;
    while (h2.nextElementSibling && h2.nextElementSibling.matches(':not(h2):not(.md-source-file)')) body.append(h2.nextElementSibling);
    h2.after(body);

    const button = document.createElement('button');
    button.type = 'button';
    button.setAttribute('aria-controls', body.id);
    const link = h2.querySelector('.headerlink');
    button.append(...[...h2.childNodes].filter(n => n !== link));
    h2.prepend(button);
    h2.classList.add('fold');

    const section = {
      h2, body,
      get open() { return !body.hasAttribute('hidden'); },
      set(open) {
        // "until-found" lets the browser's own Find look inside closed sections, and open them.
        if (open) body.removeAttribute('hidden'); else body.setAttribute('hidden', 'until-found');
        button.setAttribute('aria-expanded', open);
      },
    };
    button.addEventListener('click', () => { section.set(!section.open); label(); });
    body.addEventListener('beforematch', () => { section.set(true); label(); });
    return section;
  });
  if (sections.length < 2) return;

  const all = document.createElement('button');
  all.type = 'button';
  all.className = 'fold-all';
  const label = () => { all.textContent = sections.every(s => s.open) ? 'Close all sections' : 'Open all sections'; };
  all.addEventListener('click', () => {
    const open = !sections.every(s => s.open);
    sections.forEach(s => s.set(open));
    label();
  });
  sections[0].h2.before(all);
  sections.forEach((s, i) => s.set(i === 0));
  label();

  // A link to a heading opens the section that it's in.
  const reveal = hash => {
    let target = null;
    try { target = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1))); } catch { return null; }
    const section = target && sections.find(s => s.h2 === target || s.body.contains(target));
    if (section) { section.set(true); label(); }
    return section && target;
  };
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href*="#"]');
    if (a && a.pathname === location.pathname) reveal(a.hash);
  }, true);
  const go = () => { const t = reveal(location.hash); if (t) t.scrollIntoView(); };
  addEventListener('hashchange', go);
  go();

  // Print everything, then put the page back how it was.
  let before = null;
  addEventListener('beforeprint', () => { before = sections.map(s => s.open); sections.forEach(s => s.set(true)); });
  addEventListener('afterprint', () => { if (before) sections.forEach((s, i) => s.set(before[i])); before = null; });
})();
