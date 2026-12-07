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
    'adressblock.webp':'Eine Adresse mit drei Zeilen', 'absatz.webp':'Absatz und Abstand in der Word-Hilfe',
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
    progress = raw && raw.tasks && typeof raw.tasks === 'object' ? raw : {tasks:{}};
  }
  function stored(card) { return progress.tasks[card.id] || {checks:[],block:0}; }
  function update(mutator) {
    if (identity!==account()) loadProgress();
    const key='mediainfolab_w50_v1:'+identity;
    const latest=read(key);
    if (latest?.tasks && !document.querySelector('#storage-note:not([hidden])')) progress=latest;
    mutator(progress);
    memory.set(identity,progress);
    try {localStorage.setItem(key,JSON.stringify(progress));}
    catch {document.getElementById('storage-note').hidden=false;}
    window.dispatchEvent(new Event('w50-progress'));
  }
  function writeCard(card, changes) {
    update(p=>{
      p.tasks[card.id]=Object.assign({started:true,checks:[],block:0,done:false},p.tasks[card.id],changes);
      p.last=card.id;
    });
  }
  function statusNode(card) {
    const state=stored(card);
    const [sty,label,mark] = state.done ? ['done','Geprüft','check'] : state.started ? ['doing','Begonnen','doing'] : ['open','Offen','circle'];
    return `<span class="status ${sty}">${icon(mark)}${label}</span>`;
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
    <section class="board" aria-labelledby="board-title"><div class="section-line"><h2 id="board-title">Mein Arbeitsstand</h2><span class="small">Ihre Selbstkontrollen werden in diesem Browser gespeichert.</span></div><div class="board-grid">${boardPanel(cards.filter(c=>c.id[0]==='P'),'Pflichtaufgaben')}<div class="home-side">${boardPanel(cards.filter(c=>c.id[0]==='W'),'Wahlaufgaben')}<div class="home-help"><h3>So arbeiten Sie</h3><p>Öffnen Sie die Aufträge der Reihe nach. Vergleichen Sie Ihren Stand mit dem Muster. Haken Sie bei jeder Selbstkontrolle ab, was bereits stimmt.</p><a href="#start">Dateien und OneDrive-Ordner öffnen →</a></div></div></div></section>`;
  }
  function prep() {
    return `${pageHead('Arbeitsplatz · Vorbereitung','In OneDrive starten','Legen Sie die drei Arbeitsdateien einmal in Ihrem Schul-OneDrive ab. Anschliessend öffnen Sie sie direkt von dort in der Word-App.')}
    <div class="prep-blocks"><section class="panel prep-block"><div class="subhead"><span class="count">1</span><h2>Dateien herunterladen</h2></div><p class="flow-text">Klicken Sie jede der drei Dateien einmal an. Der Browser legt sie im Ordner <strong>Downloads</strong> ab.</p>${downloadList(starterFiles)}<details class="help50"><summary>Wo sind meine Downloads?</summary><p>Öffnen Sie mit <kbd>Ctrl + J</kbd> die Downloadliste des Browsers. Wählen Sie bei der Datei «In Ordner anzeigen».</p></details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">2</span><h2>Wochenordner anlegen</h2></div><p class="flow-text">Öffnen Sie ${external('https://www.microsoft365.com/','Microsoft 365')} mit Ihrem Schulkonto. Wählen Sie im App-Menü <strong>OneDrive</strong>, dann <strong>Meine Dateien</strong>.</p><p class="folder-path">${icon('folder')} Informatik › Textverarbeitung › <strong>Woche 50</strong></p><p>Öffnen Sie «Informatik», dann «Textverarbeitung». Wählen Sie <strong>Neu hinzufügen › Ordner</strong>, schreiben Sie <strong>Woche 50</strong> und klicken Sie auf <strong>Erstellen</strong>. Öffnen Sie den Ordner. Fehlt einer der übergeordneten Ordner, erstellen Sie ihn auf dieselbe Weise.</p></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">3</span><h2>Hochladen und benennen</h2></div><p class="flow-text">Wählen Sie im Ordner «Woche 50» <strong>Neu hinzufügen › Dateien hochladen</strong>. Öffnen Sie «Downloads». Halten Sie <kbd>Ctrl</kbd> gedrückt und klicken Sie die drei DOCX an. Bestätigen Sie mit <strong>Öffnen</strong>.</p><p>Wählen Sie bei jeder hochgeladenen Datei <strong>… › Umbenennen</strong>. Ersetzen Sie <strong>Start</strong> durch <strong>KW50_Nachname_Vorname</strong> mit Ihrem eigenen Namen. Behalten Sie die Dateiendung .docx.</p><div class="shots">${figure(guide49('onedrive-upload-neu','OneDrive-Menü mit Add new und Files upload','«Add new › Files upload» entspricht «Neu hinzufügen › Dateien hochladen».',sources49.upload))}${figure(guide49('onedrive-umbenennen','Dateimenü in OneDrive mit Umbenennen','Das Menü der gewünschten Datei öffnen und «Umbenennen» wählen.',sources49.open))}</div><details class="help50"><summary>Mein Menü heisst «Hochladen».</summary>${figure(guide49('onedrive-upload','OneDrive-Menü Hochladen','Wählen Sie «Hochladen › Dateien».',sources49.upload))}</details></section>
    <section class="panel prep-block"><div class="subhead"><span class="count">4</span><h2>Word-App öffnen</h2></div><p class="flow-text">Wählen Sie bei Ihrer <strong>Wordhilfe_KW50_…</strong> im OneDrive-Ordner <strong>… › Öffnen › In App öffnen</strong>. Bestätigen Sie bei der Rückfrage <strong>Microsoft Word öffnen</strong>.</p><p>Oben im eigenen Word-Fenster stehen Ihr Dateiname und <strong>Automatisches Speichern</strong>. Schalten Sie es ein. In der Windows-App sehen Sie dieselben Menüs für Papierformat, Tabellen und Fusszeilen wie in der Werkstatt.</p><div class="shots">${figure(guide49('onedrive-app','OneDrive mit Öffnen und In App öffnen','Öffnen Sie die umbenannte Datei in der Desktop-App.',sources49.open))}</div><details class="help50"><summary>Die Datei ist im Browser geöffnet.</summary><p>Kehren Sie zum OneDrive-Ordner zurück. Klicken Sie auf die drei Punkte neben dem Dateinamen und wählen Sie «Öffnen › In App öffnen». Auf die gleiche Weise öffnen Sie später Ihren Stundenplan und die Layout-Datei.</p></details></section></div><div class="section-end">${linkButton('#P1','P1 beginnen')}</div>`;
  }


  function allCardShots(card,idx) {
    const assigned = Object.values(shots).filter(item=>{
      const tasks=Array.isArray(item.task)?item.task:[item.task];
      return tasks.includes(card.id) && (item.block ? Number(item.block)===idx+1 : idx===0);
    });
    const specified = card.blocks[idx].shots || [];
    const list = [...(Array.isArray(specified)?specified:[specified]), ...assigned].map(asShot).filter(Boolean);
    if(card.id==='P7' && idx===2) {
      list.push(
        guide49('teams-anhaengen','Unter Meine Arbeit die Büroklammer wählen','1 · «Meine Arbeit › Anfügen» bzw. «Arbeit hinzufügen».',sources49.teams),
        guide49('teams-clouddateien','Wolkensymbol beim Eintrag Clouddateien','2 · Wählen Sie «Clouddateien». Im englischen Menü heisst der Eintrag «Cloud files».',sources49.cloud),
        guide49('teams-onedrive','OneDrive in der Teams-Dateiauswahl','3 · Öffnen Sie Ihr OneDrive und wählen Sie beide eigenen PDFs.',sources49.teams),
        guide49('teams-abgeben','Abgeben-Schaltfläche in Teams','4 · Kontrollieren Sie beide Anhänge und wählen Sie «Abgeben».',sources49.teams)
      );
    }
    return [...new Map(list.map(s=>[s.src,s])).values()];
  }
  function fallbackSample(id,n) {
    const map = {'P3-3':'stundenplan-raster.webp','P5-1':'einfuegen.webp','P6-1':'ersetzen.webp','W1-2':'stundenplan.webp','W2-1':{src:'versionstest.webp',alt:'Vergleich der beiden Fassungen',caption:'Nach dem zweiten Upload gilt Version 2 mit der Zeile «Meine neue Fassung.».'}};
    return map[id+'-'+(n+1)];
  }
  function samples(card,idx) {
    const item = card.blocks[idx].image || fallbackSample(card.id,idx);
    if(!item) return '';
    const list = Array.isArray(item)?item:[item];
    return `<section class="example-panel"><h2>So sieht es aus</h2>${list.map(figure).join('')}</section>`;
  }
  function copyBox(spec) {
    if(!spec)return '';
    const value = typeof spec==='string'?{text:spec}:spec;
    const content = value.html ? `<span style="font: bold 20pt Georgia,serif;color:#86385e">${esc(value.text)}</span>` : esc(value.text);
    return `<section class="copy-box"><h3>Text für Ihre Word-Datei</h3><div class="copy-source" tabindex="0" data-copy-source>${content}</div><button class="quiet" type="button" data-copy>${icon('copy')} Tipp kopieren</button><span class="small" role="status" data-copy-status></span></section>`;
  }
  function helpDetails(block) {
    return (block.help||[]).map(h=>`<details class="help50"><summary>${esc(h.q)}</summary><p>${rich(h.a)}</p></details>`).join('');
  }
  function time(t) {return `${Math.floor(t/3600)?Math.floor(t/3600)+':':''}${String(Math.floor(t%3600/60)).padStart(2,'0')}:${String(t%60).padStart(2,'0')}`;}
  function videoHelp(id) {
    const info=videos[id];
    if(!info)return '';
    const [start,end,topic]=info;
    return `<details class="compact-guide"><summary>Ausschnitt ansehen · ${esc(topic)} (${Math.floor((end-start)/60)}:${String((end-start)%60).padStart(2,'0')} min)</summary><p>Im Word-Tutorial von Peter Biet, ${time(start)}–${time(end)}.</p><div data-player><button type="button" class="quiet" data-video="${id}">${icon('play')} YouTube-Ausschnitt laden</button></div><p class="small">${external('https://www.youtube.com/watch?v=EbJdD68sv5M&t='+start+'s','Auf YouTube ab '+time(start)+' öffnen')}</p></details>`;
  }
  function aside(card,idx) {
    const self=idx===card.blocks.length;
    return `<aside class="sheet-aside">${self?'':samples(card,idx)}<section class="aside50"><h2>In diesem Auftrag</h2><ol class="side-route">${[...card.blocks.map(b=>b.title),'Selbstkontrolle'].map((title,n)=>`<li><button type="button" data-stage="${n}" ${n===idx?'aria-current="step"':''}><span>${n===card.blocks.length?'✓':n+1}</span><span>${esc(title)}</span></button></li>`).join('')}</ol>${videoHelp(card.id)}</section></aside>`;
  }
  function stageButtons(idx,length) {
    return `<nav class="stage-nav" aria-label="Arbeitsschritte">${idx>0?`<button type="button" class="quiet" data-stage="${idx-1}">${icon('back')} Zurück</button>`:`<a href="#uebersicht" class="textlink">Übersicht</a>`}<span class="stage-count">Schritt ${idx+1} von ${length}</span><button type="button" class="button" data-stage="${idx+1}">${idx===length-1?'Zur Selbstkontrolle':'Nächster Schritt'} ${icon('arrow')}</button></nav>`;
  }
  function blockView(card,idx) {
    const b = card.blocks[idx];
    const pictures=allCardShots(card,idx);
    const example=b.image || fallbackSample(card.id,idx);
    const smallExample=example?`<details class="mobile-example compact-guide"><summary>Muster zu diesem Schritt ansehen</summary>${(Array.isArray(example)?example:[example]).map(figure).join('')}</details>` : '';
    const sim=card.id==='P1'&&idx===0?'<details class="help50"><summary>Was ändert sich bei den drei Tastenbefehlen?</summary><w50-umbrueche></w50-umbrueche></details>':'';
    return `<article class="exercise"><header class="exercise-head"><p class="kicker">Schritt ${idx+1} von ${card.blocks.length}</p><h2 tabindex="-1" data-stage-title>${esc(b.title)}</h2></header><div class="step-body">${smallExample}
    ${card.id==='W2'&&idx===0?downloadList(['Versionstest_Start.docx','Versionstest_Stand2.docx']):''}
    <ol class="step-list">${b.steps.map(s=>`<li><span>${rich(s)}</span></li>`).join('')}</ol>
    ${copyBox(b.copy)}
    ${pictures.length?`<section class="guides"><h3 class="gallery-title">Hier klicken Sie</h3><div class="shots">${pictures.map(figure).join('')}</div></section>`:''}
    <div class="result-box"><h3>${icon('see')} Daran erkennen Sie das Ergebnis</h3><p>${rich(b.result)}</p></div>
    ${b.help?.length||sim?`<section class="help-stack"><h3>Hilfe zu diesem Schritt</h3>${helpDetails(b)}${sim}</section>`:''}
    </div>${stageButtons(idx,card.blocks.length)}</article>`;
  }
  function nextLink(card) {
    const i=cards.indexOf(card);
    if(card.id==='P7')return linkButton('#wahl','Wahlaufgabe auswählen');
    if(card.id[0]==='W')return linkButton('#wahl','Zur Wahlübersicht');
    return cards[i+1]?linkButton('#'+cards[i+1].id,'Weiter mit '+cards[i+1].id):linkButton('#uebersicht','Zur Übersicht');
  }
  function checksView(card) {
    const st=stored(card);
    const n=card.checks.filter((_,i)=>st.checks?.[i]).length;
    return `<section class="checks50"><p class="kicker">Auftrag ${esc(card.id)}</p><h2 tabindex="-1" data-stage-title>Ergebnis selbst prüfen</h2><p>Vergleichen Sie Ihr Dokument mit den Aussagen. Setzen Sie bei jeder erfüllten Aussage ein Häkchen.</p>
    <div class="check-list">${card.checks.map((c,i)=>`<label><input type="checkbox" data-check="${i}"${st.checks?.[i]?' checked':''}><span>${rich(c)}</span></label>`).join('')}</div>
    <p class="check-summary" data-check-summary>${n} von ${card.checks.length} geprüft${st.done?' · Auftrag abgeschlossen':''}</p><div class="actions"><button type="button" class="quiet" data-stage="${card.blocks.length-1}">${icon('back')} Zum letzten Schritt</button><span data-next ${st.done?'':'hidden'}>${nextLink(card)}</span></div></section>`;
  }
  function task(card,idx) {
    return `<header class="page-header"><p class="kicker">${card.id[0]==='W'?'Wahlaufgabe':'Pflichtaufgabe'} ${esc(card.id)}</p><h1 tabindex="-1">${esc(card.title)}</h1><p class="work-intro">${rich(card.goal)}</p><div class="mini-meta"><span>${icon('file')} ${esc(fileName(card.file))}</span><span aria-hidden="true">·</span>${statusNode(card)}</div></header><div class="task-layout"><div class="sheet-main">${idx===card.blocks.length?checksView(card):blockView(card,idx)}</div>${aside(card,idx)}</div>`;
  }
  function optional() {
    return `${pageHead('Nach der Teams-Abgabe','Wahlaufgaben','Wählen Sie eine Vertiefung, die Sie brauchen können. Für Ihre Änderungen verwenden Sie eine Übungskopie oder die bereitgestellten Testdateien.')}<div class="board-grid">${boardPanel(cards.filter(c=>c.id[0]==='W'),'Vertiefungen')}<div class="home-help"><h3>Abgabe kontrolliert?</h3><p>In Teams sehen Sie bei Ihrer Aufgabe die beiden PDFs und eine Bestätigung der Abgabe.</p><a href="#abgabe">Zur Anleitung für die Abgabe →</a></div></div>`;
  }
  function sourceView() {
    const urls = new Map();
    Object.values(shots).forEach(s=>{const url=s.source || s.url;if(typeof url==='string'&&/^https?:/.test(url))urls.set(url,s.sourceTitle||s.caption||s.alt||'Word-Hilfe');});
    return `${pageHead('Nachschlagen','Bildnachweise und Hilfen','Die Dokumentmuster zeigen die Ergebnisse der Werkstatt. Bei den Klickwegen können Beschriftungen je nach Sprache, Fensterbreite und Microsoft-365-Version etwas abweichen.')}<div class="prep-blocks"><section class="panel prep-block"><h2>Word für Windows</h2><ul class="source-list">${[...urls.entries()].map(([url,title])=>`<li>${external(url,title)}</li>`).join('')}<li>${external('https://www.youtube.com/watch?v=EbJdD68sv5M','Word-Tutorial von Peter Biet')}</li></ul></section><section class="panel prep-block"><h2>OneDrive und Teams</h2><ul class="source-list">${Object.entries({upload:'Microsoft · Dateien hochladen',open:'Microsoft · In der Desktop-App öffnen',turnin:'Microsoft · Teams-Aufgabe abgeben',teams:'IGS Kathi · Teams für Lernende',cloud:'StrikePlagiarism · Teams-Menü «Cloud files»'}).map(([key,title])=>`<li>${external(sources49[key],title)}</li>`).join('')}</ul></section></div>`;
  }
  function routeName() {
    const hash=location.hash.slice(1);
    if(cardMap.has(hash.toUpperCase())) return hash.toUpperCase();
    return ['start','abgabe','wahl','quellen'].includes(hash.toLowerCase())?hash.toLowerCase():'uebersicht';
  }
  function announce(msg) {document.getElementById('work-status').textContent=msg;}
  function render(resetFocus=false,register=true) {
    if(!cards.length) {book.innerHTML='<p>Die Aufträge konnten nicht geladen werden. Laden Sie die Seite neu.</p>';return;}
    const route=routeName();
    const previous=view;
    view=route==='abgabe'?'P7':route;
    const card=cardMap.get(view);
    zoomSources=[];
    if(card) {
      const end=card.blocks.length;
      activeBlock=route==='abgabe'?end-1:Math.max(0,Math.min(Number(stored(card).block)||0,end));
      if(register && (stored(card).block!==activeBlock||!stored(card).started||progress.last!==view))writeCard(card,{block:activeBlock});
      book.innerHTML=task(card,activeBlock);
    } else if(view==='start') book.innerHTML=prep();
    else if(view==='wahl')book.innerHTML=optional();
    else if(view==='quellen')book.innerHTML=sourceView();
    else book.innerHTML=home();
    document.querySelectorAll('.week-nav nav a').forEach(a=>{if(a.hash==='#'+route)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    document.title=(card?card.id+' · '+card.title:'Woche 50 · Word im Schulalltag')+' · MedienInfoLab';
    if(resetFocus && previous) {
      book.querySelector('h1')?.focus({preventScroll:true});
      document.getElementById('main').scrollIntoView({block:'start',behavior:'instant'});
    }
  }
  function changeStage(n) {
    const c=cardMap.get(view);
    if(!c || n<0||n>c.blocks.length||!Number.isInteger(n))return;
    if(routeName()==='abgabe' && n!==c.blocks.length-1)history.replaceState(null,'','#P7');
    activeBlock=n;
    writeCard(c,{block:n});
    render();
    const title=book.querySelector('[data-stage-title]');
    title?.focus({preventScroll:true});
    title?.scrollIntoView({block:'start',behavior:'instant'});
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
      p.tasks[card.id]={...current,started:true,block:card.blocks.length,checks,done};
      p.last=card.id;
    });
    const st=stored(card);
    const n=card.checks.filter((_,i)=>st.checks[i]).length;
    const text=`${n} von ${card.checks.length} geprüft${st.done?' · Auftrag abgeschlossen':''}`;
    book.querySelector('[data-check-summary]').textContent=text;
    book.querySelector('[data-next]').hidden=!st.done;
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
    status.textContent=ok?' Kopiert. Wechseln Sie nun in Word.':' Der Tipp ist markiert. Drücken Sie Ctrl + C.';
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
    if(button.hasAttribute('data-stage'))changeStage(Number(button.dataset.stage));
    else if(button.hasAttribute('data-copy'))copyText();
    else if(button.hasAttribute('data-zoom'))enlarge(Number(button.dataset.zoom));
    else if(button.hasAttribute('data-video')){
      const video=videos[button.dataset.video];
      if(!video)return;
      const [from,to,title]=video;
      button.closest('[data-player]').innerHTML=`<iframe class="chapter-video" title="${esc(title)} · Word-Tutorial" src="https://www.youtube-nocookie.com/embed/EbJdD68sv5M?start=${from}&amp;end=${to}&amp;autoplay=1&amp;rel=0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>`;
    }
  });
  book.addEventListener('change',event=>{if(event.target.matches('[data-check]'))markCheck(event.target);});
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
