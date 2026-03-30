document.addEventListener('DOMContentLoaded', () => {
  enhanceTables();
  enhanceForms();
  enhanceHeadings();
  enhanceCards();
});

function enhanceTables() {
  document.querySelectorAll('.table-responsive').forEach((wrapper) => {
    wrapper.classList.add('app-surface');
    const table = wrapper.querySelector('table');
    if (!table) return;
    table.classList.add('table-hover', 'align-middle');
    const actionCells = table.querySelectorAll('td:last-child .btn');
    actionCells.forEach((btn) => btn.classList.add('btn-icon'));
  });

  document.querySelectorAll('.row.mb-3').forEach((row) => {
    if (row.querySelector('form') && row.querySelector('.btn')) {
      row.classList.add('app-toolbar');
    }
  });
}

function enhanceForms() {
  document.querySelectorAll('form').forEach((form) => {
    form.querySelectorAll('input, select, textarea').forEach((field) => {
      const type = (field.getAttribute('type') || '').toLowerCase();
      if (!['checkbox', 'radio', 'hidden', 'submit', 'button'].includes(type)) {
        field.classList.add('form-control');
      }
    });

    form.querySelectorAll('select').forEach((field) => field.classList.add('form-select'));
    form.querySelectorAll('label').forEach((label) => label.classList.add('form-label'));
  });
}

function enhanceHeadings() {
  const main = document.querySelector('.app-content main');
  if (!main || main.querySelector('.hero-grid, .login-shell') || main.querySelector('.page-intro')) return;

  const firstHeading = main.querySelector('h1, h2, h3');
  if (!firstHeading) return;

  const intro = document.createElement('section');
  intro.className = 'page-intro';

  const copy = document.createElement('div');
  copy.innerHTML = `<div class="app-page-title">${firstHeading.textContent.trim()}</div><p>Interface reestilizada com foco em legibilidade, hierarquia visual e experiência administrativa moderna.</p>`;

  const badge = document.createElement('div');
  badge.className = 'text-md-end';
  badge.innerHTML = '<span class="badge rounded-pill text-bg-dark">CARBU · Admin</span>';

  intro.appendChild(copy);
  intro.appendChild(badge);
  firstHeading.replaceWith(intro);
}

function enhanceCards() {
  document.querySelectorAll('.card').forEach((card) => card.classList.add('app-surface'));

  document.querySelectorAll('.card-body').forEach((body) => {
    const lines = body.querySelectorAll('.card-text');
    lines.forEach((line) => {
      const text = line.textContent.trim();
      if (!text.includes(':')) return;
      const parts = text.split(':');
      if (parts.length < 2) return;
      const label = parts.shift().trim();
      const value = parts.join(':').trim();
      line.innerHTML = `<strong class="d-block mb-1 text-info-emphasis">${label}</strong><span>${value || '-'}</span>`;
    });
  });
}
