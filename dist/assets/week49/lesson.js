(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => [...root.querySelectorAll(s)];
  const account = (() => { try { return JSON.parse(localStorage.getItem('mediainfolab_student_access_v1') || '{}').email || 'guest'; } catch { return 'guest'; } })();
  const key = 'mediainfolab_word49_v1:' + account.toLowerCase();
  document.addEventListener('submit', event => { if(event.target.matches('.student-access-form')) { try { const current=JSON.parse(localStorage.getItem('mediainfolab_student_access_v1')||'{}').email; if(current && current!==account) location.reload(); } catch {} } });
  let state = {theme:'',step:'P1',checks:{},large:false};
  try { const saved=JSON.parse(localStorage.getItem(key)||'null'); if(saved && typeof saved==='object') state={...state,...saved,checks:saved.checks&&typeof saved.checks==='object'?saved.checks:{}}; } catch {}
  const validSteps = $$('[data-step]').map(x=>x.dataset.step);
  if(!validSteps.includes(state.step)) state.step='P1';
  const validThemes = $$('[data-choose-theme]').map(x=>x.dataset.chooseTheme);
  if(!validThemes.includes(state.theme)) state.theme='';
  function save() { try { localStorage.setItem(key,JSON.stringify(state)); } catch { $('#save-status').textContent='Ihr Browser kann die Häkchen nicht speichern. Ihre Word-Datei speichern Sie weiterhin in Word.'; } }
  function updateChecks(){
    $$('[data-check]').forEach(x=>x.checked=state.checks[x.dataset.check]===true);
    const n=validSteps.filter(id=>state.checks[id]).length;
    $('#progress-label').textContent=`${n} von 7 Pflichtschritten selbst geprüft`;
    $('#progress49').value=n;
    $$('[data-step-link]').forEach(x=>x.dataset.complete=String(!!state.checks[x.dataset.stepLink]));
    const all=$$('[data-final-check]');
    $('#final-status').textContent=all.every(x=>state.checks[x.dataset.check])?'Prüfliste vollständig. Öffnen Sie jetzt Teams und geben Sie Ihre DOCX-Datei ab.':'Prüfen Sie die Punkte an Ihrer Word-Datei. Die Webseite kontrolliert das Dokument nicht automatisch.';
  }
  function showStep(id,focus=false){
    if(!validSteps.includes(id))return;
    $$('[data-step]').forEach(x=>x.hidden=x.dataset.step!==id);
    $$('[data-step-link]').forEach(x=>{if(x.dataset.stepLink===id)x.setAttribute('aria-current','step');else x.removeAttribute('aria-current');});
    state.step=id;$('#resume49').href='#'+id;save();
    if(focus){ const h=$(`#${id} h3`); h.focus({preventScroll:true}); $('#werkstatt').scrollIntoView({behavior:'auto',block:'start'}); }
    // Stop an open video when moving to another learning step.
    $$('[data-step][hidden] iframe').forEach(x=>{x.closest('.video49').querySelector('[data-video]').setAttribute('aria-expanded','false');x.closest('.video49').querySelector('[data-video]').textContent='Videoausschnitt ansehen';x.parentElement.replaceChildren();});
  }
  function showTheme(id,focus=false){
    $$('[data-theme-card]').forEach(x=>x.classList.toggle('selected',x.dataset.themeCard===id));
    $$('[data-choose-theme]').forEach(x=>{const on=x.dataset.chooseTheme===id;x.setAttribute('aria-pressed',String(on));x.textContent=on?'Dieses Thema ist gewählt':'Thema wählen';});
    $$('[data-theme-material]').forEach(x=>x.hidden=x.dataset.themeMaterial!==id);
    $('#selected-materials').hidden=!id;
    state.theme=id;save();
    if(focus){ $('#selected-materials').scrollIntoView({behavior:'auto',block:'start'});$('#selected-heading').focus({preventScroll:true}); }
  }
  $$('[data-choose-theme]').forEach(x=>x.addEventListener('click',()=>showTheme(x.dataset.chooseTheme,true)));
  $$('[data-step-link]').forEach(x=>x.addEventListener('click',()=>showStep(x.dataset.stepLink,true)));
  $$('[data-check]').forEach(x=>x.addEventListener('change',()=>{state.checks[x.dataset.check]=x.checked;save();updateChecks();}));
  $$('[data-video]').forEach(button=>button.addEventListener('click',()=>{
    const box=button.closest('.video49'),slot=$('[data-video-slot]',box);
    if(slot.childElementCount){slot.replaceChildren();button.textContent='Videoausschnitt ansehen';button.setAttribute('aria-expanded','false');return;}
    const frame=document.createElement('iframe');
    frame.src=`https://www.youtube-nocookie.com/embed/${button.dataset.video}?start=${button.dataset.start}&end=${button.dataset.end}&rel=0&autoplay=1`;
    frame.title=button.dataset.title;frame.allow='autoplay; encrypted-media; picture-in-picture';frame.allowFullscreen=true;frame.referrerPolicy='strict-origin-when-cross-origin';
    slot.append(frame);button.textContent='Video schliessen';button.setAttribute('aria-expanded','true');
  }));
  $('#large-text49').addEventListener('click',()=>{state.large=!state.large;document.body.classList.toggle('large49',state.large);$('#large-text49').setAttribute('aria-pressed',String(state.large));save();});
  $('#print49').addEventListener('click',()=>window.print());
  window.addEventListener('hashchange',()=>{const id=location.hash.slice(1);if(validSteps.includes(id))showStep(id,true);});
  document.body.classList.toggle('large49',!!state.large);$('#large-text49').setAttribute('aria-pressed',String(!!state.large));
  showTheme(state.theme);showStep(validSteps.includes(location.hash.slice(1))?location.hash.slice(1):state.step);updateChecks();
  $('#resume49').href='#'+state.step;$('#resume49').dataset.stepLink=state.step;
  $('#resume49').addEventListener('click',()=>showStep(state.step,true));
})();
