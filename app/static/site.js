// Protect against accidental double submissions without changing submitted form data.
document.addEventListener('submit', (event) => {
  const form = event.target;
  if (form.dataset.sending) { event.preventDefault(); return; }
  form.dataset.sending = '1';
});
window.addEventListener('pageshow', () => document.querySelectorAll('form[data-sending]').forEach(f => delete f.dataset.sending));

// Print buttons (laporan WP / evaluasi).
document.querySelectorAll('[data-print]').forEach((btn) => btn.addEventListener('click', () => window.print()));

// Client-side table filter: text search + optional label filter. Display only; no data is changed.
function applyFilter(selector) {
  const table = document.querySelector(selector);
  if (!table) return;
  const text = document.querySelector(`[data-filter="${selector}"]`);
  const label = document.querySelector(`[data-filter-label="${selector}"]`);
  const q = text ? text.value.trim().toLowerCase() : '';
  const l = label ? label.value : '';
  let shown = 0;
  const rows = table.tBodies[0] ? table.tBodies[0].rows : [];
  for (const row of rows) {
    const ok = (!q || row.textContent.toLowerCase().includes(q)) && (!l || row.dataset.label === l);
    row.hidden = !ok;
    if (ok) shown += 1;
  }
  const count = document.querySelector(`[data-count-for="${selector}"]`);
  if (count) count.textContent = (q || l) ? `${shown} dari ${rows.length} baris` : `${rows.length} baris`;
}
document.querySelectorAll('[data-filter], [data-filter-label]').forEach((el) => {
  const selector = el.dataset.filter || el.dataset.filterLabel;
  el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', () => applyFilter(selector));
});
