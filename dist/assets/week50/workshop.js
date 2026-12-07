(function(){'use strict';
  const data = window.W50 || {};
  const cards = Array.isArray(data.cards) ? data.cards : [];
  const cardMap = new Map(cards.map(card => [card.id,card]));
  const book = document.getElementById('workbook');
  const dialog = document.getElementById('picture-dialog');
  const materialPath = 'assets/week50/material/';
  const accessKey = 'mediainfolab_student_access_v1';
  const memory = new Map();
  let view = '';
  let activeBlock = 0;
  let identity = '';
  let progress = {tasks:{}};
  let zoomSources = [];
  let focusReturn = null;
  let singleInstruction = read('mediainfolab_w50_single') === true;
  const sources49 = {
    upload:'https://support.microsoft.com/de-de/onedrive/upload-photos-and-files-to-onedrive',
    open:'https://support.microsoft.com/de-de/sharepoint/sync/open-a-onedrive-or-sharepoint-file-in-the-desktop-app-instead-of-the-browser',
    teams:'https://igs-kathi.com/wp-content/uploads/2021/02/fetch.pdf#page=5',
    cloud:'https://strikeplagiarism.com/en/assets/files/EN--MSTeams-ManualforStudents.pdf#page=2',
    turnin:'https://support.microsoft.com/de-de/education/assignments/turn-in-an-assignment-in-microsoft-teams'
  };
  const shapes = {
    arrow:'M4 12h15 M13 6l6 6-6 6',back:'M20 12H5 M11 6l-6 6 6 6',next:'m9 5 7 7-7 7',
    file:'M6 3h8l4 4v14H6z M14 3v5h4 M9 12h6 M9 16h6',
    down:'M12 3v11 m-4-4 4 4 4-4 M4 16v4h16v-4',
    zoom:'M15 15l5 5 M7 10h6 M10 7v6 M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0',
    open:'M13 4h7v7 M19 5l-9 9 M9 5H4v15h15v-5',folder:'M3 6h7l2 2h9v11H3z',
    check:'m4 12 5 5L20 6',circle:'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0',
    doing:'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0 M12 7v5l3 2',
    copy:'M8 8h12v13H8z M16 8V3H3v14h5',see:'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    play:'M8 4l12 8-12 8z',grid:'M3 4h18v16H3z M3 9h18 M9 9v11 M15 9v11',list:'M8 6h13 M8 12h13 M8 18h13 M3 6h1 M3 12h1 M3 18h1'
  };
  const icon = name => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="${shapes[name]}"/></svg>`;
  const esc = value => String(value ?? '').replace(/[&<>"']/g,char=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
  function rich(value) {
    const text=esc(value).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/«([^«»]{1,48})»/g,'<b>«$1»</b>');
    return text.replace(/\b(ctrl|shift|alt|windows)\s*\+\s*(Enter|[A-Z])\b/gi,(_,a,b)=>'<kbd>'+a[0].toUpperCase()+a.slice(1).toLowerCase()+' + '+(b.length===1?b.toUpperCase():b)+'</kbd>').replace(/`([^`]+)`/g,'<kbd>$1</kbd>').replace(/\n/g,'<br>');
  }
  const fileName = file => typeof file === 'string' ? file : file?.name || file?.file || '';
  const baseShots = data.shots || {};
  const shots = Array.isArray(baseShots) ? Object.fromEntries(baseShots.map((s,i)=>[s.id || String(i),s])) : baseShots;
  const videos = {
    P1:[2267,2574,'Absätze und Zeilenumbrüche'],P2:[9948,10121,'Seitenlayout'],
    P3:[12919,13095,'Mit Tabellen arbeiten'],P4:[10226,10405,'Kopf- und Fusszeilen'],
    P6:[13620,13760,'Suchen und Ersetzen']
  };
  const sampleTitles = {
    'zeile-spalte.webp':'Eingefügte Zeile und Spalte im Stundenplan','tipp-zeile.webp':'Die neue Tabellenzeile vor dem Einfügen des Tipps',
    'suchtreffer.webp':'Die drei Fundstellen im Dokument','zellen-verbinden.webp':'Die gemeinsame Hinweiszeile unter den Wochentagen',
    'zellen-teilen.webp':'Die Hinweiszeile mit fünf einzelnen Feldern','adressblock-vorher.webp':'Die ursprüngliche Adresszeile',
    'adressblock.webp':'Eine Adresse mit drei Zeilen', 'absatz.webp':'Einleitung und Abschnitt über Tabellen',
    'seitenumbruch.webp':'Seitenumbruch im Übungsdokument', 'a4-quer.webp':'Das Übungsblatt im A4-Querformat',
    'a3-quer.webp':'Das Übungsblatt im A3-Querformat','tabelle.webp':'Eine formatierte Tabelle',
    'stundenplan.webp':'Beispiel für einen fertigen Stundenplan','kopfzeile.webp':'Die Kopfzeile der Word-Hilfe',
    'fusszeilen.webp':'Fusszeilen auf Seite 1 und auf Seite 2','einfuegen.webp':'Eingefügter Text im Dokumentstil',
    'ersetzen.webp':'Der korrigierte Begriff im Dokument','wordhilfe-s1.webp':'Erste Seite der fertigen Word-Hilfe',
    'wordhilfe-s2.webp':'Zweite Seite der fertigen Word-Hilfe','versionstest.webp':'Nach der Wiederherstellung gilt wieder der Text von Version 1.',
    'tabellenspalte.webp':'Eine Spalte im Stundenplan','stundenplan-raster.webp':'Das Zeitraster des Stundenplans'
  };
  const starterFiles = ['Wordhilfe_Start.docx','Stundenplan_Start.docx','Layout_Start.docx'];
  function read(key) {
    try { return JSON.parse(localStorage.getItem(key) || 'null'); }
    catch { return null; }
  }
  function account() { return String(read(accessKey)?.email || 'gast').trim().toLowerCase(); }
  function loadProgress() {
    identity=account();
    const raw = read('mediainfolab_w50_v1:'+identity) || memory.get(identity);
    progress = window.Word50Progress.current(raw);
  }
  function stored(card) { return progress.tasks[card.id] || {checks:[],block:0}; }
  function update(mutator) {
    if (identity!==account()) loadProgress();
    const key='mediainfolab_w50_v1:'+identity;
    const latest=read(key);
    if (latest?.tasks && !document.querySelector('#storage-note:not([hidden])')) progress=window.Word50Progress.current(latest);
    mutator(progress);
    memory.set(identity,progress);
    try {localStorage.setItem(key,JSON.stringify(progress));}
    catch {document.getElementById('storage-note').hidden=false;}
    window.dispatchEvent(new Event('w50-progress'));
  }
  function writeCard(card, changes) {
    update(p=>{
      p.tasks[card.id]=Object.assign({started:true,checks:[],block:0,done:false,revision:2},p.tasks[card.id],changes);
      p.last=card.id;
    });
  }
  function statusNode(card) {
    const state=stored(card);
    const [sty,mark] = state.done ? ['done','check'] : state.started ? ['doing','doing'] : ['open','circle'];
    return `<span class="status ${sty}">${icon(mark)}${window.Word50Progress.label(state)}</span>`;
  }
  function row(card) {
    return `<a class="task-row${card.id[0]==='W'?' optional':''}" href="#${esc(card.id)}"><span class="task-id">${esc(card.id)}</span><span class="task-label">${esc(card.title)}</span>${statusNode(card)}${icon('next')}</a>`;
  }
  function boardPanel(items, title) {
    const n=items.filter(c=>stored(c).done).length;
    return `<section class="board-panel"><div class="panel-header"><div class="progress-title"><h3>${title}</h3><span class="small">${n} von ${items.length} geprüft</span></div><div class="meter" aria-hidden="true"><i style="width:${100*n/(items.length||1)}%"></i></div></div>${items.map(row).join('')}</section>`;
  }
  function linkButton(href,label,quiet=false,mark='arrow') {
    return `<a class="${quiet?'quiet':'button'}" href="${esc(href)}">${esc(label)} ${icon(mark)}</a>`;
  }
  function resource(name,label) {
    const stem=name.replace(/\.(docx|pdf)$/i,'');
    return `<a class="resource" download="${esc(name)}" href="/download/woche50/${encodeURIComponent(stem)}">${icon('down')} ${esc(label || name)}</a>`;
  }
  function downloadList(names) { return `<div class="download-stack">${names.map(f=>resource(f)).join('')}</div>`; }
  function external(url,label) {
    if(!/^https?:\/\//i.test(url||'')) return esc(label||'');
    return `<a target="_blank" rel="noopener noreferrer" href="${esc(url)}">${esc(label)} ${icon('open')}</a>`;
  }
  function imgRef(val) {
    if (!val) return '';
    return /^(?:https?:\/\/|\/|assets\/)/.test(val) ? val : materialPath+val;
  }
  function asShot(spec) {
    if(!spec) return null;
    if(typeof spec==='string') {
      if(shots[spec]) return asShot(shots[spec]);
      return {src:imgRef(spec),alt:sampleTitles[spec]||'Muster zum Arbeitsschritt',caption:sampleTitles[spec]||'Beispiel aus der Werkstatt'};
    }
    const url=spec.src || spec.path || spec.file || spec.image;
    return url ? {...spec,src:imgRef(url),alt:spec.alt||spec.caption||'Beispiel zum Arbeitsschritt',caption:spec.caption||spec.alt||''} : null;
  }
  function figure(spec) {
    const s=asShot(spec);
    if(!s) return '';
    const i=zoomSources.push(s)-1;
    return `<figure class="shot"><button type="button" class="zoom-thumb" data-zoom="${i}" aria-label="${esc(s.alt)} · vergrössern"><img loading="lazy" src="${esc(s.src)}" alt="${esc(s.alt)}"><span class="magnify">${icon('zoom')}</span></button><figcaption>${esc(s.caption)}</figcaption></figure>`;
  }
  function guide49(file,alt,caption,source) {
    return {src:'assets/week49/anleitung/'+file+'.webp',alt,caption,source};
  }
  function pageHead(label,title,lead) {
    return `<header class="page-header"><p class="kicker">${esc(label)}</p><h1 tabindex="-1">${esc(title)}</h1>${lead?`<p class="work-intro">${rich(lead)}</p>`:''}</header>`;
  }
  function home() {
    const last=cardMap.get(progress.last);
    const next=last && !stored(last).done ? last : cards.find(c=>c.id[0]==='P'&&!stored(c).done);
    const resume=progress.last && next;
    const allDone=cards.filter(c=>c.id[0]==='P').every(c=>stored(c).done);
    const topAction=resume ? linkButton('#'+next.id,'Bei '+next.id+' weiterarbeiten') : allDone ? linkButton('#wahl','Wahlaufgaben öffnen') : linkButton('#start','Arbeitsplatz vorbereiten');
    return `<section class="hero50"><div class="hero-copy"><p class="kicker">Woche 50 · Word für Windows</p><h1 tabindex="-1">Word im Schulalltag</h1><p class="hero-summary">Sie gestalten Ihren eigenen Stundenplan und schreiben eine zweiseitige Word-Hilfe. Am Schluss geben Sie beide Dokumente als PDF in Teams ab.</p><div class="actions">${topAction}</div></div><div class="hero-visual">${[['wordhilfe-s1.webp','Wordhilfe_Muster.pdf','Word-Hilfe'],['stundenplan.webp','Stundenplan_Muster.pdf','Stundenplan']].map(([img,pdf,title])=>`<a class="example-tile" target="_blank" rel="noopener" href="${materialPath+pdf}" aria-label="${title} · vollständiges Muster-PDF in neuem Tab öffnen"><img src="${materialPath+img}" alt=""><span>${title} ansehen ${icon('open')}</span></a>`).join('')}</div></section>
    <section class="board" aria-labelledby="board-title"><div class="section-line"><h2 id="board-title">Mein Arbeitsstand</h2><span class="small">Ihre Selbstkontrollen werden in diesem Browser gespeichert.</span></div><div class="board-grid">${boardPanel(cards.filter(c=>c.id[0]==='P'),'Pflichtaufgaben')}<div class="home-side">${boardPanel(cards.filter(c=>c.id[0]==='W'),'Wahlaufgaben')}<div class="home-help"><h3>So arbeiten Sie</h3><p>Beginnen Sie mit P1. Das Bild bei einem Schritt zeigt, wo Sie klicken oder was in Word entstehen soll. Haken Sie bei der Selbstkontrolle ab, was Sie an Ihrer Datei zeigen können.</p><a href="#start">Dateien und OneDrive-Ordner öffnen</a></div></div></div></section>`;
  }
  function prep() {
    return `${pageHead('Arbeitsplatz · Vorbereitung','Ihre drei Dateien in OneDrive','Sie brauchen Ihre Word-Hilfe, Ihren Stundenplan und einen Raumplan zum Üben. Zu Beginn liegen alle drei Dateien im gleichen Ordner.')}
    <div class="prep-blocks"><section class="panel prep-block"><div class="subhead"><span class="count">1</span><h2>Dateien herunterladen</h2></div><p class="flow-text">Klicken Sie jede Datei einmal an. Sie finden sie anschliessend in Ihrem Ordner <strong>Downloads</strong>.</p>${downloadList(starterFiles)}<div class="prep-key"><p><b>Wordhilfe</b> für die Adresse und die Word-Befehle</p><p><b>Stundenplan</b> für Ihren eigenen Wochenplan</p><p><b>Layout</b> für den Raumplan und die Suchübung</p></div><details class="help50"><summary>Wo sind meine Downloads?</summary><p>Öffnen Sie mit <kbd>Ctrl + J</kbd> die Downloadliste des Browsers. Wählen Sie bei einer Datei «In Ordner anzeigen».</p></details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">2</span><h2>Wochenordner anlegen</h2></div><ol class="prep-list"><li>Öffnen Sie ${external('https://www.microsoft365.com/','Microsoft 365')} mit Ihrem Schulkonto.</li><li>Öffnen Sie im App-Menü <b>OneDrive</b>.</li><li>Wählen Sie «Meine Dateien».</li><li>Öffnen Sie den Ordner «Informatik» und darin «Textverarbeitung».</li><li>Klicken Sie auf «Neu hinzufügen». Wählen Sie «Ordner».</li><li>Geben Sie <b>Woche 50</b> ein und bestätigen Sie mit «Erstellen».</li></ol><p class="folder-path">${icon('folder')} Informatik › Textverarbeitung › <strong>Woche 50</strong></p><details class="help50"><summary>Ein Ordner fehlt oder ist schon vorhanden.</summary><p>Erstellen Sie fehlende Ordner auf dieselbe Weise. Einen vorhandenen Ordner öffnen Sie einfach.</p></details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">3</span><h2>In OneDrive hochladen</h2></div><ol class="prep-list"><li>Öffnen Sie in OneDrive «Woche 50».</li><li>Klicken Sie auf «Neu hinzufügen».</li><li>Wählen Sie «Dateien hochladen».</li><li>Öffnen Sie im nächsten Fenster «Downloads».</li><li>Halten Sie <kbd>Ctrl</kbd> gedrückt und klicken Sie nacheinander auf die drei Startdateien.</li><li>Bestätigen Sie mit «Öffnen».</li></ol>${figure(guide49('onedrive-upload-neu','OneDrive-Menü mit Add new und Files upload','«Files upload» heisst in Ihrem deutschen OneDrive «Dateien hochladen».',sources49.upload))}<details class="help50"><summary>Bei mir steht «Hochladen».</summary><p>Wählen Sie darunter «Dateien».</p>${figure(guide49('onedrive-upload','OneDrive-Menü Hochladen','Über «Hochladen» geht es zur Dateiauswahl.',sources49.upload))}</details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">4</span><h2>Den eigenen Namen einsetzen</h2></div><ol class="prep-list"><li>Klicken Sie bei der Word-Hilfe in OneDrive auf die drei Punkte.</li><li>Wählen Sie «Umbenennen».</li><li>Ersetzen Sie <b>Start</b> durch <b>KW50_Nachname_Vorname</b>. Verwenden Sie Ihre eigenen Namen.</li><li>Machen Sie dasselbe beim Stundenplan und bei der Layout-Datei.</li></ol><p class="folder-path">So sieht ein Dateiname aus. <strong>Wordhilfe_KW50_Beispiel_Mira.docx</strong></p>${figure(guide49('onedrive-umbenennen','Dateimenü mit Umbenennen','Die Endung .docx bleibt erhalten. Blendet OneDrive sie aus, müssen Sie sie nicht eintippen.',sources49.open))}</section>
    <section class="panel prep-block"><div class="subhead"><span class="count">5</span><h2>Word auf dem Computer öffnen</h2></div><ol class="prep-list"><li>Klicken Sie bei Ihrer umbenannten Word-Hilfe auf die drei Punkte.</li><li>Wählen Sie «Öffnen».</li><li>Klicken Sie auf <b>«In App öffnen»</b>.</li></ol>${figure(guide49('onedrive-app','OneDrive mit dem Eintrag In App öffnen','Bestätigen Sie bei einer Rückfrage «Microsoft Word öffnen».',sources49.open))}<p class="flow-text">In der Windows-App finden Sie die Menüs für Tabellen, A3 und Seitenzahlen, die auf den Bildern zu sehen sind.</p><details class="help50"><summary>Mein Dokument ist im Browser geöffnet.</summary><p>Gehen Sie zurück zu Ihrem OneDrive-Ordner. Verwenden Sie dort die drei Punkte neben dem Dateinamen. Über «Öffnen» finden Sie «In App öffnen».</p></details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">6</span><h2>Bereit für P1?</h2></div><ol class="prep-list"><li>Oben im Word-Fenster steht Ihr eigener Dateiname.</li><li>«Automatisches Speichern» ist eingeschaltet.</li><li>Auf dem Blatt sehen Sie die Überschrift «Adresse schreiben».</li></ol>${linkButton('#P1/1','Mit P1 beginnen')}</section></div>`;

  }


  function copyBox(spec) {
    if(!spec) return '';
    const value = typeof spec==='string' ? {text:spec} : spec;
    const content = value.html ? `<span class="foreign-type">${esc(value.text)}</span>` : esc(value.text);
    return `<section class="copy-box"><h3>${esc(value.title || 'Text zum Kopieren')}</h3><div class="copy-source" tabindex="0" data-copy-source>${content}</div><button class="quiet" type="button" data-copy>${icon('copy')} ${esc(value.label || 'Text kopieren')}</button> <span class="small" role="status" data-copy-status></span></section>`;
  }
  function helpDetails(block) {
    return (block.help||[]).map(h=>`<details class="help50"><summary>${esc(h.q)}</summary><p>${rich(h.a)}</p>${h.download ? resource(h.download) : ''}</details>`).join('');
  }
  function time(t) {return `${Math.floor(t/3600)?Math.floor(t/3600)+':':''}${String(Math.floor(t%3600/60)).padStart(2,'0')}:${String(t%60).padStart(2,'0')}`;}
  function videoHelp(id) {
    const info=videos[id];
    if(!info)return '';
    const [start,end,topic]=info;
    return `<details class="compact-guide"><summary>Ausschnitt ansehen · ${esc(topic)} (${Math.floor((end-start)/60)}:${String((end-start)%60).padStart(2,'0')} min)</summary><p>Im Word-Tutorial von Peter Biet, ${time(start)}–${time(end)}.</p><div data-player><button type="button" class="quiet" data-video="${id}">${icon('play')} YouTube-Ausschnitt laden</button></div><p class="small">${external('https://www.youtube.com/watch?v=EbJdD68sv5M&t='+start+'s','Auf YouTube ab '+time(start)+' öffnen')}</p></details>`;
  }
  function stageUrl(card,n) {
    return '#'+card.id+'/'+(n+1);
  }
  function stageLabel(card,n) {
    return n===card.blocks.length ? 'Selbstkontrolle' : 'Schritt '+(n+1)+' von '+card.blocks.length;
  }
  function checkpoint(card) {
    const done=card.checks.filter((_,i)=>stored(card).checks?.[i]).length;
    return `${done} von ${card.checks.length} geprüft`;
  }
  function chooseTask(card) {
    return `<label class="task-picker"><span>Auftrag wechseln</span><select data-jumptask aria-label="Auftrag direkt öffnen">${['P','W'].map(group=>`<optgroup label="${group==='P'?'Pflichtaufgaben':'Wahlaufgaben'}">${cards.filter(c=>c.id[0]===group).map(c=>`<option value="${c.id}" ${c===card?'selected':''}>${c.id} · ${esc(c.title)}${stored(c).done?' · geprüft':''}</option>`).join('')}</optgroup>`).join('')}</select></label>`;
  }
  function neighbours(card) {
    const i=cards.indexOf(card);
    const prev=i ? cards[i-1] : null;
    const next=cards[i+1];
    const prevText=prev?'Vorheriger Auftrag · '+prev.id:'Zum Arbeitsplatz';
    const nextText=card.id==='P7'?'Wahlaufgaben ansehen':next?'Nächster Auftrag · '+next.id:'Zur Wahlübersicht';
    return `<a class="jump-prev" href="#${prev?prev.id:'start'}">${esc(prevText)}</a><a class="jump-next" href="#${card.id==='P7'?'wahl':next?next.id:'wahl'}">${esc(nextText)}</a>`;
  }
  function workbar(card,idx) {
    return `<nav class="workbar" aria-label="Zwischen Aufträgen wechseln"><div class="work-position"><b>${card.id}</b><span>${stageLabel(card,idx)}</span></div>${chooseTask(card)}<div class="work-neighbours">${neighbours(card)}</div></nav>`;
  }
  function stepIndex(card,idx) {
    const titles=[...card.blocks.map(b=>b.title),'Selbstkontrolle'];
    return `<nav class="step-index" aria-label="Schritte dieses Auftrags"><h2>Schritte in ${card.id}</h2><ol>${titles.map((t,n)=>`<li><a href="${stageUrl(card,n)}" ${n===idx?'aria-current="step"':''}><span>${n===card.blocks.length?'✓':n+1}</span>${esc(t)}</a></li>`).join('')}</ol></nav>`;
  }
  function stageButtons(card,idx) {
    const first=idx===0, last=idx===card.blocks.length;
    const previous=first?'':`<a class="quiet" href="${stageUrl(card,idx-1)}">Schritt zurück</a>`;
    const forward=last?'':`<a class="button" href="${stageUrl(card,idx+1)}">${idx===card.blocks.length-1?'Zur Selbstkontrolle':'Nächster Schritt'}</a>`;
    return `<nav class="stage-nav" aria-label="Schritt wechseln">${previous}<span class="stage-count">${stageLabel(card,idx)}</span>${forward}</nav>`;
  }
  function taskFooter(card) {
    return `<nav class="task-footer" aria-label="Auftrag wechseln am Seitenende"><span>Auftrag wechseln</span><div>${neighbours(card)}</div></nav>`;
  }
  function questionBox(q) {
    if(!q) return '';
    return `<fieldset class="quick-question"><legend>Kurz entscheiden</legend><p>${esc(q.prompt)}</p><div class="answers">${q.answers.map((a,i)=>`<button type="button" class="quiet" data-answer="${i}" aria-pressed="false">${esc(a.text)}</button>`).join('')}</div><p class="feedback" role="status" aria-live="polite"></p></fieldset>`;
  }
  function action(s,b,number,current) {
    const a=typeof s==='string'?{text:s}:s;
    let visual='';
    if(a.visual) {
      const chosen=asShot(a.visual);
      if(chosen) {
        const caption = a.caption || chosen.caption;
        visual=figure({...chosen,caption,alt:shots[a.visual]?chosen.alt:caption});
      }
    }
    return `<li data-line="${number}" style="--line-number:'${number+1}'" ${singleInstruction&&number!==current?'hidden':''}><div class="action-body"><p class="action-text">${rich(a.text)}</p>${a.copyHere?copyBox(b.copy):''}${visual}${a.hint?`<details class="line-hint"><summary>Hilfe dazu</summary><p>${rich(a.hint)}</p></details>`:''}</div></li>`;
  }
  function blockView(card,idx) {
    const b=card.blocks[idx];
    const state=stored(card);
    const current=Math.min(Math.max(state.lineStage===idx?Number(state.line)||0:0,0),b.steps.length-1);
    const images=b.image?(Array.isArray(b.image)?b.image:[b.image]):[];
    const sample=images.map(img=>{const s=asShot(img);return figure({...s,caption:b.imageCaption||b.result,alt:s.alt==='Muster zum Arbeitsschritt'?b.result:s.alt});}).join('');
    const sim=card.id==='P1' && idx===0 ? '<details class="help50"><summary>Was bewirken die drei Tastenbefehle?</summary><w50-umbrueche></w50-umbrueche></details>' : '';
    return `<article class="exercise"><header class="exercise-head"><p class="kicker">${esc(card.id)} · ${stageLabel(card,idx)}</p><h2 tabindex="-1" data-stage-title>${esc(b.title)}</h2>${b.why?`<p class="lesson-why">${rich(b.why)}</p>`:''}<p class="active-file">${icon('file')} Datei <strong>${esc(b.file||fileName(card.file))}</strong></p></header>
      <div class="step-body">${b.downloads?downloadList(b.downloads):''}<div class="reading-tools"><span>Anleitung lesen</span><div role="group" aria-label="Anzeige der Anweisungen"><button type="button" data-mode="all" aria-pressed="${!singleInstruction}">Alle</button><button type="button" data-mode="single" aria-pressed="${singleInstruction}">Einzeln</button></div></div><ol class="step-list action-list" data-lines>${b.steps.map((s,n)=>action(s,b,n,current)).join('')}</ol>
      <div class="line-controls" data-line-controls ${singleInstruction?'':'hidden'}><span role="status" data-line-count>Anweisung ${current+1} von ${b.steps.length}</span><button class="quiet" type="button" data-line-move="-1" ${current===0?'disabled':''}>Eine zurück</button><button class="quiet" type="button" data-line-move="1" ${current===b.steps.length-1?'disabled':''}>Eine weiter</button></div>
      ${b.copy && !b.steps.some(s=>s.copyHere)?copyBox(b.copy):''}
      <section class="result-box"><h3>${icon('see')} Prüfen Sie Ihr Ergebnis</h3><p>${rich(b.result)}</p>${sample}</section>
      ${b.practice?`<section class="transfer"><h3>Jetzt selbst anwenden</h3><p>${rich(b.practice)}</p></section>`:''}${questionBox(b.question)}
      ${b.help?.length||sim?`<section class="help-stack"><h3>Falls Sie feststecken</h3>${helpDetails(b)}${sim}</section>`:''}
      </div>${stageButtons(card,idx)}</article>`;
  }
  function updateReading(mode,offset=0) {
    const card=cardMap.get(view);
    const block=card?.blocks[activeBlock];
    if(!block)return;
    const state=stored(card);
    const previous=state.lineStage===activeBlock ? Number(state.line)||0 : 0;
    const line=Math.max(0,Math.min(previous+offset,block.steps.length-1));
    if(mode) {
      singleInstruction=mode==='single';
      try{localStorage.setItem('mediainfolab_w50_single',JSON.stringify(singleInstruction));}catch{}
    }
    if(offset)writeCard(card,{lineStage:activeBlock,line});
    book.querySelectorAll('[data-mode]').forEach(el=>el.setAttribute('aria-pressed',String((el.dataset.mode==='single')===singleInstruction)));
    book.querySelectorAll('[data-line]').forEach(el=>{el.hidden=singleInstruction&&Number(el.dataset.line)!==line;});
    book.querySelector('[data-line-controls]').hidden=!singleInstruction;
    book.querySelector('[data-line-count]').textContent='Anweisung '+(line+1)+' von '+block.steps.length;
    book.querySelector('[data-line-move="-1"]').disabled=line===0;
    book.querySelector('[data-line-move="1"]').disabled=line===block.steps.length-1;
    if(offset)book.querySelector('[data-lines]').scrollIntoView({block:'start',behavior:'instant'});
  }
  function checksView(card) {
    const st=stored(card);
    return `<section class="checks50"><p class="kicker">Auftrag ${esc(card.id)} · Selbstkontrolle</p><h2 tabindex="-1" data-stage-title>Prüfen Sie Ihre Arbeit</h2><p>Öffnen Sie Ihr Ergebnis in Word oder im PDF. Haken Sie ab, was Sie darin zeigen können.</p>
    <div class="check-list">${card.checks.map((c,i)=>`<label><input type="checkbox" data-check="${i}"${st.checks?.[i]?' checked':''}><span>${rich(c)}</span></label>`).join('')}</div>
    <p class="check-summary" data-check-summary>${checkpoint(card)}${st.done?' · Auftrag abgeschlossen':''}</p>
    <div class="actions"><a href="${stageUrl(card,0)}" class="quiet">Ersten Schritt öffnen</a><span data-next>${card.id==='P7'?linkButton('#wahl','Wahlaufgabe auswählen'):card.id[0]==='W'?linkButton('#wahl','Weitere Wahlaufgaben'):linkButton('#P'+(Number(card.id.slice(1))+1),'Weiter mit P'+(Number(card.id.slice(1))+1))}</span></div>
    ${stageButtons(card,card.blocks.length)}</section>`;
  }
  function task(card,idx) {
    const index=stepIndex(card,idx);
    const legacy=stored(card).previousChecks ? '<div class="prior-work">Ihr früherer Arbeitsstand ist gespeichert. Prüfen Sie die neuen Übungen mit der Selbstkontrolle.</div>' : '';
    return `${workbar(card,idx)}<header class="page-header lesson-title"><div><p class="kicker">${card.id[0]==='W'?'Wahlaufgabe':'Pflichtaufgabe'} ${esc(card.id)}${card.duration?' · '+esc(card.duration):''}</p><h1 tabindex="-1">${esc(card.title)}</h1><p class="work-intro">${rich(card.goal)}</p></div><div class="mini-meta">${statusNode(card)}</div></header>${legacy}
    <details class="mobile-route"><summary>${stageLabel(card,idx)} · Schritte anzeigen</summary>${index}</details>
    <div class="task-layout"><div class="sheet-main">${idx===card.blocks.length?checksView(card):blockView(card,idx)}${taskFooter(card)}</div><aside class="sheet-aside"><div class="side-card">${index}${videoHelp(card.id)}</div></aside></div>`;
  }
  function optional() {
    const photos={W1:'zellen-verbinden.webp',W2:'versionstest.webp',W3:'wahl-weg-seiten.svg',W4:'wahl-tausch.svg',W5:'wahl-raumhinweis.svg',W6:'wahl-ausleihe-endstand.svg'};
    const hints={W1:'Zellen verbinden und teilen',W2:'Eine frühere Dateifassung zurückholen',W3:'Absätze, Seitenumbruch und Fusszeile',W4:'Zeilen, Spalten und Fachfarben',W5:'A3, Schriftgrösse und Lesbarkeit',W6:'Mehrere Word-Funktionen ohne Vorlage anwenden'};
    return `${pageHead('Wahlaufgaben · nach der Abgabe','Was möchten Sie vertiefen?','Wählen Sie nach der Teams-Abgabe einen Auftrag. Wenn Sie fertig sind, dürfen Sie einen weiteren wählen. Sie arbeiten an Übungskopien oder neuen Dokumenten.')}<div class="choice-grid">${cards.filter(c=>c.id[0]==='W').map(c=>`<a class="choice-card" href="#${c.id}"><div class="choice-preview"><img loading="lazy" src="${materialPath+photos[c.id]}" alt=""></div><div class="choice-line"><span class="task-id opt">${c.id}</span><span class="small">${esc(c.duration||'')}</span></div><h2>${esc(c.title)}</h2><p>${esc(hints[c.id])}</p>${statusNode(c)}</a>`).join('')}</div><div class="task-footer"><span>Ihre zwei PDFs</span><div><a href="#abgabe">Teams-Abgabe nachsehen</a><a href="#uebersicht">Mein Arbeitsstand</a></div></div>`;

  }
  function sourceView() {
    const urls = new Map();
    Object.values(shots).forEach(s=>{const url=s.source || s.url;if(typeof url==='string'&&/^https?:/.test(url))urls.set(url,s.sourceTitle||s.caption||s.alt||'Word-Hilfe');});
    return `${pageHead('Nachschlagen','Bildnachweise und Hilfen','Die Dokumentmuster zeigen die Ergebnisse der Werkstatt. Bei den Klickwegen können Beschriftungen je nach Sprache, Fensterbreite und Microsoft-365-Version etwas abweichen.')}<div class="prep-blocks"><section class="panel prep-block"><h2>Word für Windows</h2><ul class="source-list">${[...urls.entries()].map(([url,title])=>`<li>${external(url,title)}</li>`).join('')}<li>${external('https://www.youtube.com/watch?v=EbJdD68sv5M','Word-Tutorial von Peter Biet')}</li></ul></section><section class="panel prep-block"><h2>OneDrive und Teams</h2><ul class="source-list">${Object.entries({upload:'Microsoft · Dateien hochladen',open:'Microsoft · In der Desktop-App öffnen',turnin:'Microsoft · Teams-Aufgabe abgeben',teams:'IGS Kathi · Teams für Lernende',cloud:'StrikePlagiarism · Teams-Menü «Cloud files»'}).map(([key,title])=>`<li>${external(sources49[key],title)}</li>`).join('')}</ul></section></div>`;
  }
  function routeName() {
    const top=location.hash.slice(1).split('/')[0];
    if(cardMap.has(top.toUpperCase())) return top.toUpperCase();
    return ['start','abgabe','wahl','quellen'].includes(top.toLowerCase())?top.toLowerCase():'uebersicht';
  }
  function announce(msg) {document.getElementById('work-status').textContent=msg;}
  function render(resetFocus=false,register=true) {
    if(!cards.length) {book.innerHTML='<p>Die Aufträge konnten nicht geladen werden. Laden Sie die Seite neu.</p>';return;}
    const route=routeName(), previous=view, previousBlock=activeBlock;
    view=route==='abgabe'?'P7':route;
    const card=cardMap.get(view);
    zoomSources=[];
    if(card) {
      const end=card.blocks.length, part=location.hash.split('/')[1];
      const specified=/^[1-9]\d*$/.test(part||'');
      const position=specified?Number(part)-1:Number(stored(card).block)||0;
      activeBlock=route==='abgabe'?end-1:Math.max(0,Math.min(position,end));
      if(route===view && !specified)history.replaceState(null,'',stageUrl(card,activeBlock));
      if(register && (stored(card).block!==activeBlock||!stored(card).started||progress.last!==view))writeCard(card,{block:activeBlock});
      book.innerHTML=task(card,activeBlock);
    } else if(view==='start') book.innerHTML=prep();
    else if(view==='wahl')book.innerHTML=optional();
    else if(view==='quellen')book.innerHTML=sourceView();
    else book.innerHTML=home();
    document.querySelectorAll('.week-nav nav a').forEach(a=>{if(a.hash==='#'+route)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    document.title=(card?card.id+' · '+card.title:'Woche 50 · Word im Schulalltag')+' · MedienInfoLab';
    if(resetFocus && previous) {
      const within=previous===view && previousBlock!==activeBlock;
      const target=within ? book.querySelector('[data-stage-title]') : book.querySelector('h1');
      target?.focus({preventScroll:true});
      const scrollTarget=within ? book.querySelector('.exercise-head,.checks50') : document.getElementById('main');
      scrollTarget?.scrollIntoView({block:'start',behavior:'instant'});
    }
  }
  function markCheck(input) {
    const card=cardMap.get(view);
    if(!card)return;
    const idx=Number(input.dataset.check);
    update(p=>{
      const current=p.tasks[card.id]||{};
      const checks=Array.isArray(current.checks)?current.checks.slice():[];
      checks[idx]=input.checked;
      const done=card.checks.every((_,i)=>!!checks[i]);
      p.tasks[card.id]={...current,revision:2,rechecked:true,started:true,block:card.blocks.length,checks,done};
      p.last=card.id;
    });
    const st=stored(card);
    const n=card.checks.filter((_,i)=>st.checks[i]).length;
    const text=`${n} von ${card.checks.length} geprüft${st.done?' · Auftrag abgeschlossen':''}`;
    book.querySelector('[data-check-summary]').textContent=text;

    book.querySelector('.mini-meta .status').outerHTML=statusNode(card);
    announce(text);
  }
  async function copyText(){
    const c=cardMap.get(view);
    const spec=c?.blocks[activeBlock]?.copy;
    if(!spec)return;
    const plain=typeof spec==='string'?spec:spec.text;
    const status=book.querySelector('[data-copy-status]');
    let ok=false;
    try{
      if(spec.html && window.ClipboardItem && navigator.clipboard?.write) {
        await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([spec.html],{type:'text/html'}),'text/plain':new Blob([plain],{type:'text/plain'})})]);ok=true;
      } else if(!spec.html && navigator.clipboard?.writeText) {await navigator.clipboard.writeText(plain);ok=true;}
    } catch{}
    if(!ok){
      const source=book.querySelector('[data-copy-source]');
      const range=document.createRange();range.selectNodeContents(source);
      const selection=getSelection();selection.removeAllRanges();selection.addRange(range);
      try{ok=document.execCommand('copy');}catch{}
      if(ok)selection.removeAllRanges();
    }
    status.textContent=ok?' Kopiert. Wechseln Sie nun in Word.':' Der Text ist markiert. Drücken Sie Ctrl + C.';
  }
  function enlarge(i) {
    const shot=zoomSources[i];
    if(!shot)return;
    focusReturn=document.activeElement;
    const img=document.getElementById('picture-view');
    img.src=shot.src;img.alt=shot.alt;
    const cap=document.getElementById('picture-caption');
    cap.textContent=shot.caption;
    if(/^https?:\/\//.test(shot.source||''))cap.insertAdjacentHTML('beforeend',' · '+external(shot.source,'Bildquelle'));
    dialog.showModal();
  }
  book.addEventListener('click',event=>{
    const button=event.target.closest('button');
    if(!button) return;
    if(button.hasAttribute('data-mode'))updateReading(button.dataset.mode);
    else if(button.hasAttribute('data-line-move'))updateReading(null,Number(button.dataset.lineMove));
    else if(button.hasAttribute('data-answer')){
      const q=cardMap.get(view)?.blocks[activeBlock]?.question;
      const chosen=q?.answers[Number(button.dataset.answer)];
      if(!chosen)return;
      const group=button.closest('.quick-question');
      group.querySelectorAll('[data-answer]').forEach(b=>{b.setAttribute('aria-pressed',String(b===button));b.classList.remove('correct','retry');});
      button.classList.add(chosen.right?'correct':'retry');
      group.querySelector('.feedback').textContent=chosen.feedback;
    }
    else if(button.hasAttribute('data-copy'))copyText();
    else if(button.hasAttribute('data-zoom'))enlarge(Number(button.dataset.zoom));
    else if(button.hasAttribute('data-video')){
      const video=videos[button.dataset.video];
      if(!video)return;
      const [from,to,title]=video;
      button.closest('[data-player]').innerHTML=`<iframe class="chapter-video" title="${esc(title)} · Word-Tutorial" src="https://www.youtube-nocookie.com/embed/EbJdD68sv5M?start=${from}&amp;end=${to}&amp;autoplay=1&amp;rel=0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>`;
    }
  });
  book.addEventListener('change',event=>{if(event.target.matches('[data-check]'))markCheck(event.target); else if(event.target.matches('[data-jumptask]') && cardMap.has(event.target.value))location.hash=event.target.value;});
  dialog.querySelector('[data-close]').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>focusReturn?.focus());
  document.querySelector('.skip-link').addEventListener('click',event=>{event.preventDefault();document.getElementById('main').focus();});
  const fontButton=document.getElementById('text-size');
  function fontSize(large){
    document.documentElement.classList.toggle('w50-large',large);
    fontButton.setAttribute('aria-pressed',String(large));
    fontButton.textContent=large?'A−':'A+';
    fontButton.setAttribute('aria-label',large?'Standardschriftgrösse':'Grössere Schrift');
  }
  fontSize(read('mediainfolab_w50_large')===true);
  fontButton.addEventListener('click',()=>{
    const large=fontButton.getAttribute('aria-pressed')!=='true';fontSize(large);
    try{localStorage.setItem('mediainfolab_w50_large',JSON.stringify(large));}catch{}
  });
  window.addEventListener('hashchange',()=>render(true));
  window.addEventListener('storage',event=>{
    if(event.key===accessKey || event.key==='mediainfolab_w50_v1:'+identity){loadProgress();render(false,false);}
  });
  document.addEventListener('submit',event=>{
    if(!event.target.matches('.student-access-form'))return;
    queueMicrotask(()=>{if(account()!==identity){loadProgress();render();}});
  },true);
  window.addEventListener('pageshow',event=>{if(event.persisted){loadProgress();render(false,false);}});
  loadProgress();
  render(false,identity!=='gast');

})();
