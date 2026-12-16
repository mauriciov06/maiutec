/* MAIUTEC — portafolio: filtros por categoría y visor de imágenes */
{
  // ---- Filtros (proyectos.html) ----
  const bar = document.querySelector('.filters');
  const cards = [...document.querySelectorAll('.bento .pcard')];
  const empty = document.querySelector('.empty');
  const status = document.getElementById('filter-status');

  const apply = (cat) => {
    let shown = 0;
    cards.forEach((c) => {
      const match = cat === 'todos' || (c.dataset.cat || '').split(' ').includes(cat);
      c.classList.toggle('hide', !match);
      c.classList.remove('pop');
      if (match) { void c.offsetWidth; c.classList.add('pop'); shown++; }
    });
    document.querySelector('.bento')?.classList.toggle('filtered', cat !== 'todos');
    if (empty) empty.style.display = shown ? 'none' : 'block';
    if (status) status.textContent = `${shown} proyecto${shown === 1 ? '' : 's'} mostrado${shown === 1 ? '' : 's'}`;
    bar?.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.f === cat)));
  };

  if (bar) {
    // Contadores por categoría
    bar.querySelectorAll('button').forEach((b) => {
      const f = b.dataset.f;
      const n = f === 'todos' ? cards.length : cards.filter((c) => (c.dataset.cat || '').split(' ').includes(f)).length;
      const s = document.createElement('span'); s.textContent = n; b.appendChild(s);
    });
    bar.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      apply(b.dataset.f);
      try { history.replaceState(null, '', b.dataset.f === 'todos' ? location.pathname : '#' + b.dataset.f); } catch (_) {}
    });
    const fromHash = (location.hash || '').slice(1);
    if (fromHash && bar.querySelector(`[data-f="${CSS.escape(fromHash)}"]`)) apply(fromHash);
  }

  // ---- Visor de imágenes (páginas de detalle) ----
  const triggers = document.querySelectorAll('[data-zoom]');
  if (triggers.length) {
    const lb = document.createElement('div');
    lb.className = 'lb';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', 'Vista ampliada');
    lb.innerHTML = '<img alt=""><button type="button" aria-label="Cerrar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';
    document.body.appendChild(lb);
    const img = lb.querySelector('img');
    const close = lb.querySelector('button');
    let last = null;
    const open = (src, alt, from) => {
      img.src = src; img.alt = alt || '';
      last = from; lb.classList.add('open'); close.focus();
      document.body.style.overflow = 'hidden';
    };
    const shut = () => { lb.classList.remove('open'); document.body.style.overflow = ''; last?.focus(); };
    triggers.forEach((t) => t.addEventListener('click', () => {
      const i = t.querySelector('img') || t;
      open(t.dataset.zoom || i.currentSrc || i.src, i.alt, t);
    }));
    close.addEventListener('click', shut);
    lb.addEventListener('click', (e) => { if (e.target === lb) shut(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && lb.classList.contains('open')) shut(); });
  }
}
