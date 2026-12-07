// The lesson stores its checks per school account on this device.
(() => {
  'use strict';
  const rows = Array.from(document.querySelectorAll('[data-week50-task]'));
  const required = rows.filter(row => row.dataset.week50Task.startsWith('P'));
  const optional = rows.filter(row => row.dataset.week50Task.startsWith('W'));

  function readState() {
    try {
      const identity = JSON.parse(localStorage.getItem('mediainfolab_student_access_v1'));
      const account = String(identity?.email || '').trim().toLowerCase() || 'gast';
      return window.Word50Progress.current(JSON.parse(localStorage.getItem('mediainfolab_w50_v1:' + account)));
    } catch { return {}; }
  }

  function refresh() {
    const state = readState();
    for (const row of rows) {
      const task = state.tasks?.[row.dataset.week50Task];
      const status = task?.done ? 'checked' : task?.started ? 'started' : 'open';
      row.dataset.status = status;
      row.querySelector('[data-week50-status]').textContent = window.Word50Progress.label(task);
    }
    for (const [kind, group] of [['required', required], ['optional', optional]]) {
      const done = group.filter(row => row.dataset.status === 'checked').length;
      document.querySelector(`[data-week50-group="${kind}"]`).textContent = `${done} von ${group.length} geprüft`;
      if (kind === 'required') document.querySelector('[data-week50-count]').textContent = `${done} von ${group.length} Pflichtaufgaben geprüft`;
    }

    const link = document.querySelector('[data-week50-next]');
    let target = 'start';
    let label = 'Arbeitsplatz vorbereiten';
    if (rows.some(row => row.dataset.status !== 'open')) {
      const pending = required.filter(row => row.dataset.status !== 'checked');
      const next = pending.find(row => row.dataset.week50Task === state.last && row.dataset.status === 'started') || pending[0];
      if (next) {
        target = next.dataset.week50Task;
        label = 'Weiter mit ' + target;
      } else {
        const choice = optional.find(row => row.dataset.status === 'started');
        target = choice?.dataset.week50Task || 'wahl';
        label = choice ? 'Weiter mit ' + target : 'Wahlaufgaben ansehen';
      }
    }
    link.href = 'woche50.html#' + target;
    link.textContent = label;
  }

  window.Word50Overview = {refresh};
  window.addEventListener('w50-progress', refresh);
  document.addEventListener('submit', event => {
    if (event.target.matches('.student-access-form')) refresh();
  });
  window.addEventListener('pageshow',refresh);
  window.addEventListener('storage',refresh);
  refresh();
})();
