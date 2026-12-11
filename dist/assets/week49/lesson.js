(() => {
  'use strict';
  const find = (selector, parent = document) => parent.querySelector(selector);
  const all = (selector, parent = document) => Array.from(parent.querySelectorAll(selector));
  const byId = id => document.getElementById(id);
  if (new URLSearchParams(location.search).get('klasse') === 'GS1D') {
    document.title = 'GS1D · Woche 50 · Text und Bild gestalten · MedienInfoLab';
    byId('gs1d-week-note').hidden = false;
    all('[data-gs1d-text]').forEach(element => { element.textContent = element.dataset.gs1dText; });
  }
  const accountKey = 'mediainfolab_student_access_v1';
  function account() {
    try { return String(JSON.parse(localStorage.getItem(accountKey) || '{}').email || 'guest').toLowerCase(); }
    catch { return 'guest'; }
  }
  const identity = account();
  const key = 'mediainfolab_word49_v1:' + identity;
  const sections = all('main > section');
  const stepIds = all('[data-step]').map(step => step.id);
  const steps = stepIds.map(byId);
  const themeButtons = all('[data-choose-theme]');
  const taskId = /^(P[1-7]|W[1-6])$/;
  function readState(fallback = {}) {
    let saved;
    try { saved = JSON.parse(localStorage.getItem(key)) || {}; }
    catch { saved = fallback; }
    return {
      ...saved,
      theme: themeButtons.some(button => button.dataset.chooseTheme === saved.theme) ? saved.theme : '',
      step: stepIds.includes(saved.step) ? saved.step : 'P1',
      mode: saved.mode === 'begleitet' ? 'begleitet' : 'kurz',
      large: saved.large === true,
      checks: saved.checks && typeof saved.checks === 'object' ? saved.checks : {},
      started: saved.started && typeof saved.started === 'object' ? saved.started : {},
    };
  }
  let state = readState();
  let storageAvailable = true;
  let activeStep = '';
  function save(change) {
    const current = storageAvailable ? readState(state) : state;
    state = {...current, ...change};
    if (change.checks) state.checks = {...current.checks, ...change.checks};
    if (change.started) state.started = {...current.started, ...change.started};
    try { localStorage.setItem(key, JSON.stringify(state)); storageAvailable = true; }
    catch {
      storageAvailable = false;
      byId('save-status').textContent = 'Ihr Browser kann die Häkchen nur bis zum Schliessen dieser Seite behalten.';
    }
  }
  document.addEventListener('submit', event => {
    if (event.target.matches('.student-access-form') && account() !== identity) location.reload();
  });
  function refreshProgress() {
    all('[data-check]').forEach(box => { box.checked = state.checks[box.dataset.check] === true; });
    const done = stepIds.filter(id => state.checks[id] === true).length;
    byId('progress49').value = done;
    byId('progress-label').textContent = `${done} von ${stepIds.length} selbst geprüft`;
    all('[data-step-link]').forEach(link => { link.dataset.complete = String(state.checks[link.dataset.stepLink] === true); });
    const complete = all('[data-final-check]').every(box => box.checked);
    byId('final-status').textContent = complete ? 'Schlusskontrolle vollständig. Prüfen Sie die Abgabebestätigung in Teams.' : 'Setzen Sie jedes Häkchen nach der Kontrolle in Word.';
    const nextLabel = find('[data-next-label]');
    if (nextLabel) nextLabel.textContent = state.checks['teams-confirmed'] === true ? 'Pflichtteil abgeschlossen' : 'Teams zeigt «Abgegeben»?';
    window.Word49Board.refresh(state);
  }
  function renderTheme() {
    all('[data-theme-card]').forEach(card => card.classList.toggle('selected', card.dataset.themeCard === state.theme));
    themeButtons.forEach(button => {
      const selected = button.dataset.chooseTheme === state.theme;
      button.setAttribute('aria-pressed', String(selected));
      button.textContent = selected ? 'Gewählt' : 'Thema wählen';
    });
    all('[data-theme-material]').forEach(material => { material.hidden = material.dataset.themeMaterial !== state.theme; });
    byId('selected-materials').hidden = !state.theme;
    all('[data-guide-empty]').forEach(hint => { hint.hidden = Boolean(state.theme); });
    all('[data-guide-for]').forEach(panel => { panel.hidden = panel.dataset.guideFor !== state.theme; });
    all('[data-guide-theme]').forEach(select => { select.value = state.theme; });

  }
  themeButtons.forEach(button => button.addEventListener('click', () => {
    save({theme: button.dataset.chooseTheme}); renderTheme(); refreshProgress();
    if (location.hash !== '#selected-materials') location.hash = 'selected-materials';
    else moveTo(byId('selected-materials'), byId('selected-heading'));
  }));
  all('[data-guide-theme]').forEach(select => select.addEventListener('change', () => {
    save({theme: select.value}); renderTheme(); refreshProgress();
  }));
  // Keep source and licence links when pasting the credit into desktop Word.
  all('[data-copy-credit]').forEach(button => button.addEventListener('click', async () => {
    const credit = byId(button.dataset.copyCredit);
    const status = find('[role="status"]', button.parentElement);
    const links = all('a', credit).map(link => link.href);
    const plain = credit.textContent + (links.length ? ' ' + links.join(' · ') : '');
    try {
      if (!navigator.clipboard?.write || typeof ClipboardItem === 'undefined') throw new Error('manual copy');
      await navigator.clipboard.write([new ClipboardItem({
        'text/html': new Blob([credit.outerHTML], {type: 'text/html'}),
        'text/plain': new Blob([plain], {type: 'text/plain'})
      })]);
      status.textContent = 'Kopiert. In Word am Ende mit ctrl + V einfügen.';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(credit);
      selection.removeAllRanges();
      selection.addRange(range);
      let copied = false;
      try { copied = document.execCommand('copy'); } catch { /* Keep selection for manual copy. */ }
      status.textContent = copied ? 'Kopiert. In Word am Ende mit ctrl + V einfügen.' : 'Die Zeile ist markiert. Drücken Sie ctrl + C, dann in Word ctrl + V.';
    }
  }));
  function renderMode() {
    const guided = state.mode === 'begleitet';
    document.body.classList.toggle('guided49', guided);
    all('[data-mode]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.mode === state.mode)));
    all('[data-guide49]', byId(activeStep || state.step)).forEach(details => { details.open = guided; });
  }
  all('[data-mode]').forEach(button => button.addEventListener('click', () => {
    save({mode: button.dataset.mode}); renderMode(); stopHiddenVideos();
  }));
  function renderStep(id) {
    steps.forEach(step => { step.hidden = step.id !== id; });
    all('.step-nav49 [data-step-link]').forEach(link => {
      if (link.dataset.stepLink === id) link.setAttribute('aria-current', 'step');
      else link.removeAttribute('aria-current');
    });
    byId('step-picker49').value = id;
    if (activeStep !== id) {
      save({step: id}); activeStep = id; renderMode();
    }
  }
  byId('step-picker49').addEventListener('change', event => { location.hash = event.target.value; });
  function moveTo(element, focusTarget = element) {
    if (!focusTarget.hasAttribute('tabindex')) focusTarget.tabIndex = -1;
    focusTarget.focus({preventScroll: true});
    element.scrollIntoView({block: 'start', behavior: 'instant'});
  }
  function renderExample(key) {
    all('[data-example-panel]').forEach(item => { item.hidden = item.dataset.examplePanel !== key; });
    all('[data-example]').forEach(link => {
      if (link.dataset.example === key) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  }
  function route(focus) {
    const hash = location.hash.slice(1);
    let target = byId(hash) || byId('uebersicht');
    if (!target.closest('main > section')) target = byId('uebersicht');
    if (hash === 'selected-materials' && !state.theme) target = byId('thema');
    const section = sections.find(item => item.contains(target));
    sections.forEach(item => { item.hidden = item !== section; });
    const currentNav = section.id === 'beispiel' ? 'uebersicht' : section.id;
    all('[data-route]').forEach(link => {
      if (link.dataset.route === currentNav) link.setAttribute('aria-current', 'page');
      else link.removeAttribute('aria-current');
    });
    if (section.id === 'werkstatt') renderStep(stepIds.includes(hash) ? hash : state.step);
    if (section.id === 'beispiel') renderExample(target.dataset.examplePanel || 'titel');
    if (target.matches('details')) target.open = true;
    stopHiddenVideos();
    if (!focus) return;
    if (target.id === 'selected-materials') moveTo(target, byId('selected-heading'));
    else if (target.id === 'auftraege') moveTo(target, find('h2', target));
    else if (target.dataset.examplePanel) moveTo(find('.example-panel49'), find('h3', target));
    else if (target.matches('details')) moveTo(target, find('summary', target));
    else if (section.id === 'werkstatt') moveTo(section, find('h3', byId(state.step)));
    else moveTo(section, find('h1,h2', section));
  }
  window.addEventListener('hashchange', () => route(true));
  all('[data-check]').forEach(box => box.addEventListener('change', () => {
    const id = box.dataset.check;
    const change = {checks: {[id]: box.checked}};
    if (taskId.test(id)) change.started = {[id]: true};
    save(change); refreshProgress();
  }));
  document.addEventListener('word49:start', event => {
    const id = event.detail?.id;
    if (!taskId.test(id)) return;
    save({started: {[id]: true}}); refreshProgress();
  });
  function syncProgress() {
    if (account() !== identity) { location.reload(); return; }
    if (!storageAvailable) return;
    state = readState(state);
    renderTheme(); renderSize(); refreshProgress();
  }
  window.addEventListener('pageshow', event => { if (event.persisted) syncProgress(); });
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === accountKey || event.key === null) syncProgress();
  });
  function closeVideo(wrapper) {
    find('[data-video-slot]', wrapper).replaceChildren();
    const button = find('[data-video]', wrapper);
    button.setAttribute('aria-expanded', 'false'); button.textContent = 'Videoausschnitt ansehen';
  }
  function stopHiddenVideos() {
    all('[data-video-slot] iframe').forEach(frame => {
      if (frame.closest('[hidden], details:not([open])')) closeVideo(frame.closest('.video49'));
    });
  }
  document.addEventListener('toggle', stopHiddenVideos, true);
  all('[data-video]').forEach(button => button.addEventListener('click', () => {
    const wrapper = button.closest('.video49');
    const slot = find('[data-video-slot]', wrapper);
    if (slot.childElementCount) return closeVideo(wrapper);
    const frame = document.createElement('iframe');
    frame.src = `https://www.youtube-nocookie.com/embed/${button.dataset.video}?start=${button.dataset.start}&end=${button.dataset.end}&rel=0&autoplay=1`;
    frame.title = button.dataset.title;
    frame.allow = 'autoplay; encrypted-media; picture-in-picture';
    frame.allowFullscreen = true; frame.referrerPolicy = 'strict-origin-when-cross-origin';
    slot.append(frame); button.textContent = 'Video schliessen'; button.setAttribute('aria-expanded', 'true');
  }));
  function renderSize() {
    document.documentElement.classList.toggle('large49', !!state.large);
    byId('large-text49').setAttribute('aria-pressed', String(!!state.large));
  }
  byId('large-text49').addEventListener('click', () => { save({large: !state.large}); renderSize(); });
  byId('print49').addEventListener('click', () => window.print());
  all('[data-original-src]').forEach(button => button.addEventListener('click', () => {
    const slot = find('[data-original-slot]', button.parentElement);
    const opening = !slot.hasChildNodes();
    button.setAttribute('aria-expanded', String(opening));
    if (!opening) { slot.replaceChildren(); return; }
    const image = new Image();
    image.alt = button.dataset.originalAlt;
    image.referrerPolicy = 'no-referrer';
    image.addEventListener('error', () => { slot.textContent = 'Das Bild konnte nicht geladen werden. Öffnen Sie die Microsoft-Quelle unten.'; });
    image.src = button.dataset.originalSrc;
    slot.append(image);
  }));
  const zoom = byId('zoom49');
  if (typeof zoom.showModal === 'function') {
    all('.g49-shot a,.wc49-figure a,.wc49-shot a,.help49 a:has(>img),.cx-task a:has(>img)').forEach(link => {
      const model = link.closest('figure') || link;
      const image = find('img', model);
      if (!image) return;
      link.addEventListener('click', event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        const shown = find('img', zoom);
        shown.src = image.currentSrc || image.src; shown.alt = image.alt;
        find('figcaption', zoom).textContent = (find('figcaption', model)?.textContent || image.alt).replace(/Bild vergrössern\s*$/, '').trim();
        zoom.showModal();
      });
    });
    find('button', zoom).addEventListener('click', () => zoom.close());
    zoom.addEventListener('click', event => { if (event.target === zoom) zoom.close(); });
  }
  renderTheme(); renderSize(); refreshProgress(); route(false);
})();
