// Menu mobile
const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!open));
    toggle.setAttribute('aria-label', open ? 'Abrir menu' : 'Fechar menu');
    nav.classList.toggle('is-open', !open);
  });
  nav.addEventListener('click', (e) => {
    if (e.target.closest('a')) { nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); toggle.setAttribute('aria-label', 'Abrir menu'); }
  });
}

// Acordeão de serviços: um aberto por vez
document.querySelectorAll('.service-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    const item = btn.closest('.service');
    const willOpen = btn.getAttribute('aria-expanded') !== 'true';
    document.querySelectorAll('.service').forEach((s) => {
      const b = s.querySelector('.service-btn');
      const p = s.querySelector('.service-panel');
      const open = s === item && willOpen;
      b.setAttribute('aria-expanded', String(open));
      p.hidden = !open;
      s.classList.toggle('is-open', open);
    });
  });
});

// Filtro de cases
const filterBtns = document.querySelectorAll('[data-filter]');
if (filterBtns.length) {
  const cards = document.querySelectorAll('[data-tags]');
  const status = document.getElementById('filter-status');
  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const f = btn.dataset.filter;
      filterBtns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
      let shown = 0;
      cards.forEach((c) => {
        const match = f === 'todos' || c.dataset.tags.split('|').includes(f);
        c.hidden = !match;
        if (match) shown++;
      });
      if (status) status.textContent = shown === 1 ? '1 case' : shown + ' cases';
    });
  });
}

// Ano no rodapé
const y = document.getElementById('year');
if (y) y.textContent = new Date().getFullYear();
