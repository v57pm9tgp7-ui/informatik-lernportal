/* Shared task overview for the portal and the Word workbook. */
(() => {
  'use strict';

  const groups = [
    {
      kind: 'required', name: 'Pflichtaufgaben', help: 'P1 bis P7 bearbeiten und die Word-Datei bis 12.05 Uhr in Teams abgeben.',
      tasks: [
        ['P1', 'Dateien in OneDrive hochladen'],
        ['P2', 'Wichtige Wörter hervorheben'],
        ['P3', 'Absätze und Liste ordnen'],
        ['P4', 'Überschriften formatieren'],
        ['P5', 'Bild und Bildnachweis einfügen'],
        ['P6', 'Zwei Bildumbrüche vergleichen'],
        ['P7', 'Datei testen und in Teams abgeben']
      ]
    },
    {
      kind: 'optional', name: 'Wahlaufgaben', help: 'Erst wenn Teams «Abgegeben» zeigt: bei Zeit eine der sechs Aufgaben wählen.',
      tasks: [
        ['W1', 'Text passend einfügen'],
        ['W2', 'Format übertragen'],
        ['W3', 'Bild zuschneiden'],
        ['W4', 'Drei Textumbrüche vergleichen'],
        ['W5', 'Vier Formatierungsfehler beheben'],
        ['W6', 'PDF erstellen und prüfen']
      ]
    }
  ];
  const statusLabels = {open: 'Offen', started: 'In Arbeit', checked: 'Selbst geprüft'};
  const portal = !document.body.classList.contains('kw49');
  const prefix = portal ? 'woche49.html' : '';

  function readState() {
    try {
      const identity = JSON.parse(localStorage.getItem('mediainfolab_student_access_v1'));
      const account = String(identity?.email || 'guest').toLowerCase();
      return JSON.parse(localStorage.getItem('mediainfolab_word49_v1:' + account)) || {};
    } catch { return {}; }
  }

  function taskStatus(state, id) {
    if (state.checks?.[id] === true) return 'checked';
    if (state.started?.[id] === true) return 'started';
    return 'open';
  }

  function nextAction(state) {
    if (state.checks?.['teams-confirmed'] !== true) {
      if (state.checks?.['folder-ready'] !== true) return ['ordner', 'Wochenordner vorbereiten'];
      if (!/^[A-E]$/.test(state.theme || '')) return ['thema', 'Thema und Startdatei wählen'];
      const next = groups[0].tasks.find(([id]) => taskStatus(state, id) !== 'checked');
      return next ? [next[0], 'Weiter mit ' + next[0]] : ['abgabe', 'Zur Teams-Abgabe'];
    }
    if (groups[1].tasks.some(([id]) => taskStatus(state, id) === 'checked')) return ['auftraege', 'Meinen Arbeitsstand ansehen'];
    const started = groups[1].tasks.find(([id]) => taskStatus(state, id) === 'started');
    if (started) return [started[0], 'Wahlaufgabe ' + started[0] + ' fortsetzen'];
    return ['wahl', 'Bei Zeit eine Wahlaufgabe wählen'];
  }

  function groupMarkup(group) {
    const rows = group.tasks.map(([id, title]) =>
      `<li><a class="wb49-row" href="${prefix}#${id}" data-wb49-row="${id}">
        <span class="wb49-code">${id}</span><span class="wb49-name">${title}</span>
        <span class="wb49-status"><span class="wb49-icon" aria-hidden="true"></span><span data-wb49-status></span></span>
      </a></li>`
    ).join('');
    return `<section class="wb49-group wb49-${group.kind}" aria-label="${group.name}">
      <header><div class="wb49-group-heading"><h3>${group.name}</h3><span class="wb49-count" data-wb49-count="${group.kind}"></span></div>
      <p>${group.help}</p></header><ol>${rows}</ol></section>`;
  }

  function makeBoard(board) {
    board.innerHTML = `<div class="wb49-heading"><div><h2>Mein Arbeitsstand</h2>
      <p>Wählen Sie eine Aufgabe, um sie zu öffnen oder weiterzubearbeiten.</p></div></div>
      <div class="wb49-columns">${groups.map(groupMarkup).join('')}</div>
      <details class="wb49-help"><summary>Wie wird mein Arbeitsstand angezeigt?</summary>
      <div><p>Mit «Bearbeitung beginnen» setzen Sie die Aufgabe auf «In Arbeit». Prüfen Sie am Ende Ihr Ergebnis in Word. Setzen Sie danach das Häkchen bei der Selbstkontrolle. Die Übersicht zeigt dann «Selbst geprüft».</p>
      <p>Ihr Stand gehört zu Ihrer Schulmail in diesem Browser auf diesem Gerät. Geben Sie die fertige Word-Datei in der Teams-Aufgabe ab.</p></div></details>`;
  }

  function addStartControls() {
    if (portal) return;
    for (const {tasks} of groups) {
      for (const [id] of tasks) {
        const task = document.getElementById(id);
        if (!task || task.querySelector('[data-wb49-start]')) continue;
        const anchor = task.querySelector('.wc49-goal, .cx-goal');
        if (!anchor) continue;
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'wb49-begin';
        button.dataset.wb49Start = id;
        button.addEventListener('click', () => {
          if (button.getAttribute('aria-disabled') === 'true') return;
          document.dispatchEvent(new CustomEvent('word49:start', {detail: {id}}));
        });
        anchor.after(button);
      }
    }
  }

  function refresh(state = readState()) {
    document.querySelectorAll('[data-word49-board]').forEach(board => {
      if (!board.querySelector('.wb49-columns')) makeBoard(board);
      for (const group of groups) {
        let done = 0;
        for (const [id] of group.tasks) {
          const status = taskStatus(state, id);
          if (status === 'checked') done++;
          const row = board.querySelector(`[data-wb49-row="${id}"]`);
          row.dataset.status = status;
          row.querySelector('[data-wb49-status]').textContent = statusLabels[status];
        }
        board.querySelector(`[data-wb49-count="${group.kind}"]`).textContent = `${done} von ${group.tasks.length} geprüft`;
      }
    });
    document.querySelectorAll('[data-wb49-start]').forEach(button => {
      const status = taskStatus(state, button.dataset.wb49Start);
      button.dataset.status = status;
      button.setAttribute('aria-disabled', String(status !== 'open'));
      button.textContent = status === 'open' ? 'Bearbeitung beginnen' : statusLabels[status];
    });
    const [target, label] = nextAction(state);
    document.querySelectorAll('[data-word49-next], #home-start49').forEach(link => {
      link.href = prefix + '#' + target;
      link.textContent = label;
    });
    const progress = document.querySelector('[data-word49-progress]');
    if (progress) {
      const checked = groups[0].tasks.filter(([id]) => taskStatus(state, id) === 'checked').length;
      progress.hidden = !state.theme && !checked;
      progress.textContent = `${checked} von 7 Pflichtaufgaben selbst geprüft.`;
    }
  }

  window.Word49Board = {refresh};
  addStartControls();
  refresh();
  if (portal) {
    // The portal already refreshes its dashboard on pageshow, visibility and storage changes.
    // A successful sign-in on this page changes the account without navigating.
    document.addEventListener('submit', event => {
      if (event.target.matches('.student-access-form')) refresh();
    });
  }
})();
