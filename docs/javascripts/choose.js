// Choose your project: turns the table on the page into buttons for problems A, B and C.
// Nothing is saved or sent. Without JavaScript, students see the plain table.
(() => {
  const holder = document.querySelector('.problem-matrix');
  const table = holder && holder.querySelector('table');
  if (!table) return;
  const el = (tag, props = {}, ...kids) => {
    const node = Object.assign(document.createElement(tag), props);
    node.append(...kids);
    return node;
  };
  const LETTERS = ['A', 'B', 'C'];
  const rows = [...table.tBodies[0].rows].map(r => [...r.cells].map(c => c.textContent.trim()));
  const picks = { A: {}, B: {}, C: {} };
  const names = {};

  const nameRow = el('div', { className: 'pm-names' });
  LETTERS.forEach(l => {
    names[l] = el('input', { type: 'text', maxLength: 80, autocomplete: 'off', placeholder: l === 'C' ? 'Optional' : 'In a few words' });
    names[l].addEventListener('input', update);
    nameRow.append(el('label', {}, el('b', { textContent: `Problem ${l}` }), names[l]));
  });

  const questions = rows.map(([question, ...choices], q) => {
    const grid = el('table', { className: 'pm-grid' });
    grid.append(el('caption', { textContent: `${q + 1}. ${question}` }));
    grid.append(el('thead', {}, el('tr', {}, el('td'), ...LETTERS.map(l => el('th', { scope: 'col', textContent: l })))));
    const body = el('tbody');
    choices.forEach((choice, i) => {
      const line = el('tr', {}, el('th', { scope: 'row', textContent: choice }));
      LETTERS.forEach(l => {
        const radio = el('input', { type: 'radio', name: `pm-${q}-${l}`, autocomplete: 'off', ariaLabel: `Problem ${l}: ${choice}` });
        radio.addEventListener('change', () => { picks[l][q] = i; update(); });
        line.append(el('td', {}, el('label', {}, radio)));
      });
      body.append(line);
    });
    grid.append(body);
    return grid;
  });

  // The same rule as Step 2 on the page and the printed sheet: where are most (three or more) of the answers?
  function verdict(l) {
    const got = Object.values(picks[l]);
    if (got.length < rows.length) return [`${got.length} of ${rows.length} answered`, ''];
    if (got.filter(i => i < 2).length >= 3) return ['Mostly on the left.', 'Try a different problem.'];
    if (got.filter(i => i > 2).length >= 3) return ['Mostly on the right.', 'This could be your problem. Go to Step 3.'];
    return ['In the middle, or spread out.', 'Compare it with your others. You can still choose it, if you’re willing to do the research.'];
  }
  const title = l => `Problem ${l}${names[l].value.trim() ? `: ${names[l].value.trim()}` : ''}`;
  const used = () => LETTERS.filter(l => Object.keys(picks[l]).length);

  const results = el('div', { className: 'pm-results' });
  results.setAttribute('aria-live', 'polite');
  const copy = el('button', { type: 'button', className: 'md-button', textContent: 'Copy my answers' });
  const clear = el('button', { type: 'button', className: 'md-button', textContent: 'Start again' });
  const buttons = el('p', { className: 'pm-buttons' }, copy, ' ', clear);
  const copied = el('textarea', { className: 'pm-copy', readOnly: true, hidden: true, ariaLabel: 'Your answers, ready to copy' });

  function update() {
    copied.hidden = true;
    copy.textContent = 'Copy my answers';
    buttons.hidden = !used().length;
    results.replaceChildren(...used().map(l => {
      const track = el('div', { className: 'pm-track', ariaHidden: 'true' });
      for (let i = 0; i < 5; i++) track.append(el('span', { textContent: '●'.repeat(Object.values(picks[l]).filter(p => p === i).length) }));
      const [where, next] = verdict(l);
      return el('div', { className: 'pm-card' }, el('b', { textContent: title(l) }), track,
        el('div', { className: 'pm-ends', ariaHidden: 'true' }, el('span', { textContent: '← Not this one yet' }), el('span', { textContent: 'This could be it →' })), el('div', {}, el('b', { textContent: where }), ` ${next}`));
    }));
  }

  copy.addEventListener('click', async () => {
    copied.value = used().map(l => [title(l), ...rows.map(([q, ...c], i) => `- ${q} ${i in picks[l] ? c[picks[l][i]] : '(no answer)'}`), verdict(l).join(' ').trim()].join('\n')).join('\n\n');
    try {
      await navigator.clipboard.writeText(copied.value);
      copy.textContent = 'Copied. Paste it into your folio';
    } catch {
      copied.hidden = false; // the browser blocked it, so show the text to copy by hand
      copied.select();
    }
  });
  clear.addEventListener('click', () => {
    LETTERS.forEach(l => { picks[l] = {}; names[l].value = ''; });
    holder.querySelectorAll('input[type=radio]').forEach(r => { r.checked = false; });
    update();
  });

  holder.replaceChildren(nameRow, ...questions, results, buttons, copied,
    el('p', { className: 'pm-note', textContent: 'Your answers stay on this page and aren’t saved. Copy them into your folio before you leave.' }));
  update();
})();
