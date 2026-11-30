(() => {
  'use strict';
  const find = (selector, parent = document) => parent.querySelector(selector);
  const all = (selector, parent = document) => Array.from(parent.querySelectorAll(selector));
  const byId = id => document.getElementById(id);
  const accountKey = 'mediainfolab_student_access_v1';
  function account() {
    try { return String(JSON.parse(localStorage.getItem(accountKey) || '{}').email || 'guest').toLowerCase(); }
    catch { return 'guest'; }
  }
  const identity = account();
  const key = 'mediainfolab_word49_v1:' + identity;
  let state = {theme: '', step: 'P1', checks: {}, large: false, mode: 'kurz'};
  try {
    const old = JSON.parse(localStorage.getItem(key));
    if (old && typeof old === 'object') state = {...state, ...old};
  } catch { /* In private browsing the page can still be used without storage. */ }
  if (!state.checks || typeof state.checks !== 'object') state.checks = {};
  const sections = all('main > section');
  const steps = all('[data-step]');
  const stepIds = steps.map(s => s.id);
  const themeButtons = all('[data-choose-theme]');
  if (!themeButtons.some(button => button.dataset.chooseTheme === state.theme)) state.theme = '';
  if (!stepIds.includes(state.step)) state.step = 'P1';
  if (state.mode !== 'begleitet') state.mode = 'kurz';
  let activeStep = '';
  function save() {
    try { localStorage.setItem(key, JSON.stringify(state)); }
    catch { byId('save-status').textContent = 'Ihr Browser kann die Häkchen nur bis zum Schliessen dieser Seite behalten.'; }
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
    const start = byId('home-start49');
    const next = stepIds.find(id => !state.checks[id]);
    start.href = !state.theme ? '#thema' : next ? '#' + next : '#abgabe';
    start.textContent = !state.theme ? 'Thema wählen' : next ? 'Weiter bei ' + next : 'Zur Teams-Abgabe';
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
  }
  themeButtons.forEach(button => button.addEventListener('click', () => {
    state.theme = button.dataset.chooseTheme;
    save(); renderTheme(); refreshProgress();
    if (location.hash !== '#selected-materials') location.hash = 'selected-materials';
    else moveTo(byId('selected-materials'), byId('selected-heading'));
  }));
  function renderMode() {
    const guided = state.mode === 'begleitet';
    document.body.classList.toggle('guided49', guided);
    all('[data-mode]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.mode === state.mode)));
    all('[data-guide49]', byId(state.step)).forEach(details => { details.open = guided; });
  }
  all('[data-mode]').forEach(button => button.addEventListener('click', () => {
    state.mode = button.dataset.mode; save(); renderMode(); stopHiddenVideos();
  }));
  function renderStep(id) {
    steps.forEach(step => { step.hidden = step.id !== id; });
    all('.step-nav49 [data-step-link]').forEach(link => {
      if (link.dataset.stepLink === id) link.setAttribute('aria-current', 'step');
      else link.removeAttribute('aria-current');
    });
    byId('step-picker49').value = id;
    if (activeStep !== id) {
      state.step = id; activeStep = id; save(); renderMode();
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
    else if (target.dataset.examplePanel) moveTo(find('.example-panel49'), find('h3', target));
    else if (target.matches('details')) moveTo(target, find('summary', target));
    else if (section.id === 'werkstatt') moveTo(section, find('h3', byId(state.step)));
    else moveTo(section, find('h1,h2', section));
  }
  window.addEventListener('hashchange', () => route(true));
  all('[data-check]').forEach(box => box.addEventListener('change', () => {
    state.checks[box.dataset.check] = box.checked; save(); refreshProgress();
  }));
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
  byId('large-text49').addEventListener('click', () => { state.large = !state.large; renderSize(); save(); });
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
    all('.wc49-figure a,.wc49-shot a,.help49 a:has(>img),.cx-task a:has(>img)').forEach(link => {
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
