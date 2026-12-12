// Protect against accidental double submissions without changing submitted form data.
document.addEventListener('submit', (event) => {
  const form = event.target;
  if (form.dataset.sending) { event.preventDefault(); return; }
  form.dataset.sending = '1';
});
window.addEventListener('pageshow', () => document.querySelectorAll('form[data-sending]').forEach(f => delete f.dataset.sending));
