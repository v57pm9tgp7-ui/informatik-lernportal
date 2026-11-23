(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => [...root.querySelectorAll(s)];
  const escape = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const coaching = {
    'werkstatt-werbespot': {
      next: 'Bringen Sie die vorhandenen Bilder oder Szenen in eine verständliche Reihenfolge: Gegenstand zeigen, Nutzen sichtbar machen, klar abschliessen. Ergänzen Sie nur die wirklich fehlende Szene.',
      test: 'Spielen Sie den ganzen Spot ab und stoppen Sie die Zeit. Sind es 15–30 Sekunden? Ist der Gegenstand erkennbar, sind Texte lesbar und ist der Ton angenehm? Bei Bildwerbung: vier Folien mit je fünf Sekunden prüfen.',
      rescue: 'Vereinbaren Sie mit Herrn Marti einen kurzen, vollständigen Spot aus Ihrem vorhandenen Material. Wenn Filmen nicht mehr klappt, ist die Bildwerbung mit vier Folien eine bereits vorgesehene Möglichkeit.',
      tip: 'Ein einfacher Schluss genügt: Gegenstand noch einmal zeigen und einen kurzen Satz ergänzen. Fertigstellen geht vor zusätzlichen Effekten.'
    },
    'werkstatt-geschichte': {
      next: 'Ergänzen Sie die fehlenden Enden und verlinken Sie beide Entscheidungsstellen. Prüfen Sie, ob jede Auswahl tatsächlich zu einer passenden Folie führt.',
      test: 'Starten Sie die Bildschirmpräsentation mit F5. Spielen Sie alle Entscheidungswege durch. Sind beide Entscheidungen und drei unterschiedliche Enden erreichbar?',
      rescue: 'Zeigen Sie Herrn Marti Ihre bisherigen Folien. Vereinbaren Sie bei Bedarf eine kürzere, vollständige Geschichte mit einer Entscheidung und zwei fertigen Enden. Erst nach der Absprache gilt dieser kleinere Umfang.',
      tip: 'Verknüpfung in PowerPoint: Text oder Form markieren → Einfügen → Link → im aktuellen Dokument die Zielfolie wählen. Testen Sie im Präsentationsmodus.'
    },
    'werkstatt-plakat': {
      next: 'Vervollständigen Sie die wichtigen Angaben. Ordnen Sie Titel, Hauptinformation und Details klar an. Bewahren Sie die Ausgangsversion für den Vergleich auf.',
      test: 'Betrachten Sie das Plakat in normaler Grösse. Finden Sie Thema, Zeit, Ort oder die anderen wichtigen Angaben sofort? Sind Ausgangsversion und drei erklärte Änderungen dabei?',
      rescue: 'Konzentrieren Sie sich auf ein Plakat. Korrigieren Sie zuerst fehlende Informationen, dann Schriftgrössen und Abstände. Drei kurze, konkrete Erklärungen genügen.',
      tip: 'Formulieren Sie konkret: «Das Datum ist jetzt grösser, damit man es schneller findet.»'
    },
    'werkstatt-app': {
      next: 'Ergänzen Sie die fehlenden Bildschirme. Verbinden Sie die Knöpfe mit den passenden Folien. Sorgen Sie für einen verständlichen Weg zurück.',
      test: 'Starten Sie mit F5 und klicken Sie den ganzen Bedienweg durch. Sind fünf Bildschirme verbunden? Funktionieren Auswahl und Rückweg? Halten Sie kurz fest, was Sie getestet und gegebenenfalls korrigiert haben.',
      rescue: 'Vereinbaren Sie bei Bedarf mit Herrn Marti einen kleineren, abgeschlossenen Bedienweg aus den vorhandenen Ansichten. Alle für diesen Weg benötigten Knöpfe müssen funktionieren.',
      tip: 'PowerPoint: Form markieren → Einfügen → Link → im aktuellen Dokument die Zielfolie wählen. Beim normalen Bearbeiten reagieren Knöpfe anders als in der Präsentation.'
    },
    'kurz-nachrichten': {
      next: 'Prüfen Sie die drei Nachrichten. Ergänzen Sie bei jeder Ihre Entscheidung und einen sicheren nächsten Schritt.',
      test: 'Kann man bei jeder Nachricht verstehen, woran Sie Ihre Entscheidung festmachen? Ist der nächste Schritt sicher und konkret?',
      rescue: 'Bearbeiten Sie eine Nachricht nach der anderen vollständig. Nutzen Sie die Hinweise auf der Projektseite. Fehlende Begründungen sind wichtiger als lange Texte.',
      tip: 'Schauen Sie auf Absender, Linkziel und Aufforderung. Ein bekannter Markenname allein beweist nicht, dass eine Nachricht echt ist.'
    },
    'kurz-bildausschnitt': {
      next: 'Wählen Sie zwei deutlich unterschiedliche Ausschnitte desselben Bildes. Ergänzen Sie zu jedem eine passende Überschrift.',
      test: 'Sind beide Ausschnitte vorhanden? Beschreibt Ihre Erklärung, was jeweils sichtbar ist oder fehlt und wie sich dadurch der Eindruck verändert?',
      rescue: 'Beginnen Sie mit einem weiten und einem engen Ausschnitt. Erklären Sie den Unterschied in zwei klaren Sätzen. Sie brauchen keine zusätzlichen Bilder.',
      tip: 'Nutzen Sie im Browserprojekt die Funktion zum Sichern des Arbeitsstands. Ein Screenshot ergänzt Ihre Sicherung, ersetzt sie aber nicht.'
    },
    'kurz-plakat': {
      next: 'Ordnen Sie die vorhandenen Angaben: Titel zuerst, dann die wichtigsten Informationen. Vereinheitlichen Sie Schriftgrössen und Abstände.',
      test: 'Sind alle Informationen erhalten geblieben? Ist die Lesereihenfolge klar? Sind drei konkrete Verbesserungen mit einer kurzen Begründung vorhanden?',
      rescue: 'Verbessern Sie zuerst nur die Reihenfolge, die Grösse des Titels und die Abstände. Damit können Sie bereits drei sinnvolle Änderungen erklären.',
      tip: 'Speichern Sie auf der Projektseite den Arbeitsstand als Datei und verschieben Sie ihn in Ihren Projektordner.'
    },
    'kurz-storyboard': {
      next: 'Vervollständigen Sie die sechs Szenen: kleine Panne, Versuch und verständliche Lösung. Legen Sie für jede Szene fest, was genau im Bild zu sehen ist.',
      test: 'Lesen Sie die sechs Bilder von links nach rechts. Ist die Handlung ohne gesprochene Erklärung nachvollziehbar? Gibt es einen erkennbaren Schluss?',
      rescue: 'Vereinfachen Sie die Handlung. Ein Gegenstand, eine kleine Schwierigkeit und eine Lösung reichen. Die sechs Szenen dürfen schlicht gezeichnet sein.',
      tip: 'Eine Nahaufnahme zeigt ein wichtiges Detail. Eine weite Aufnahme zeigt, wo die Handlung spielt.'
    },
    'projekt-tutorial': {
      next: 'Ergänzen Sie den fehlenden Schritt zwischen Start und Ergebnis. Wählen Sie gut erkennbare Bilder und kurze Handlungsanweisungen.',
      test: 'Führen Sie den Vorgang selbst genau nach Ihrer Anleitung aus. Gelingt er ohne Raten? Sind mindestens fünf Bildschritte oder ein verständliches Video von 60–90 Sekunden vorhanden?',
      rescue: 'Beschränken Sie sich auf einen einzigen konkreten Vorgang. Wenn der Videoschnitt zu lange dauert, besprechen Sie mit Herrn Marti eine Bildanleitung aus vorhandenen Aufnahmen.',
      tip: 'Beginnen Sie jeden Schritt mit einer Handlung: «Öffnen Sie …», «Wählen Sie …», «Speichern Sie …». Markieren Sie im Bild genau die betreffende Stelle.'
    },
    'projekt-cockpit': {
      next: 'Vervollständigen Sie auf Ihrer OneNote-Seite die vier Bereiche Aufgaben, Termine, Schnellzugriffe und nächstes Ziel.',
      test: 'Öffnen Sie die Seite neu. Sind wichtige Angaben aktuell? Funktionieren die Schnellzugriffe? Ist Ihr nächster Schritt so konkret, dass Sie sofort damit beginnen könnten?',
      rescue: 'Eine einzige übersichtliche Seite reicht. Tragen Sie pro Bereich zuerst nur die aktuell wichtigsten Angaben ein.',
      tip: 'Verwenden Sie echte, für Sie nützliche Einträge. Die Seite bleibt Ihre persönliche Arbeitsgrundlage; Sie müssen private Inhalte nicht anderen zeigen.'
    },
    'projekt-dokumente': {
      next: 'Bringen Sie die drei vorgesehenen Seiten in eine PDF. Prüfen Sie Reihenfolge, Ausrichtung und vollständige Seitenränder.',
      test: 'Öffnen Sie die gespeicherte PDF aus Ihrem Ordner. Sind es drei Seiten? Können Sie den kleinsten Text lesen? Ist nichts abgeschnitten oder doppelt?',
      rescue: 'Kümmern Sie sich zuerst um die unlesbarste oder fehlende Seite. Ein erneuter sauberer Scan hilft mehr als viele nachträgliche Effekte.',
      tip: 'Geben Sie der fertigen Datei einen verständlichen Namen. Für Hilfe beim Scannen finden Sie den Guide auf der Startseite unter den früheren Wochen.'
    },
    'projekt-faktencheck': {
      next: 'Formulieren Sie die geprüfte Behauptung genau. Ergänzen Sie zwei nachvollziehbare Quellen, die entscheidenden Belege und Ihr Urteil.',
      test: 'Öffnen Sie beide Quellenlinks. Stützen die Belege wirklich Ihr Urteil? Ist erkennbar, ob die Behauptung stimmt, falsch oder noch nicht ausreichend belegt ist?',
      rescue: 'Untersuchen Sie nur eine klar begrenzte Behauptung. Wenn die Belege nicht reichen, formulieren Sie ein begründetes «nicht ausreichend belegt». Erfinden Sie keine Sicherheit.',
      tip: 'Zwei Webseiten, die denselben Text übernehmen, sind keine zwei unabhängigen Bestätigungen. Halten Sie fest, was die Quelle tatsächlich zeigt.'
    },
    'projekt-lifehacks': {
      next: 'Vervollständigen Sie Ihre fünf Tricks. Ergänzen Sie jeweils Nutzen, kurze Anleitung und einen eigenen Testnachweis.',
      test: 'Probieren Sie die Tricks selbst aus. Kann man jeden Trick anhand Ihrer Erklärung nachmachen? Zeigen Ihre Nachweise eigene Versuche?',
      rescue: 'Vereinbaren Sie bei Bedarf mit Herrn Marti eine kleinere Zahl vollständig getesteter Tricks. Streichen Sie keine Pflichtteile ohne Absprache.',
      tip: 'Ein Testnachweis kann ein eigener Screenshot mit einem kurzen Satz sein: «Mit Ctrl + F habe ich den Begriff auf dieser Seite gefunden.»'
    },
    'musik-elektronik': {
      next: 'Öffnen Sie Ihren bisherigen Arbeitsstand des Musikprojekts. Vervollständigen Sie die zwei Varianten und den Wechsel dazwischen.',
      test: 'Hören Sie die gespeicherte Audiodatei an. Ist ein verständlicher Verlauf zu hören? Lässt sich die Projektdatei wieder laden und bearbeiten?',
      rescue: 'Arbeiten Sie mit Ihrem vorhandenen Loop weiter. Vereinbaren Sie mit Herrn Marti einen kurzen, abgeschlossenen Verlauf aus diesem Material.',
      tip: 'Hier geht es um Ihr bereits begonnenes Projekt «Vom Loop zum Live-Set». Die freie EasyRave-Entdeckung aus der ersten Lektion hat keine Abgabepflicht.'
    }
  };
  function init() {
    $$('[data-large-text]').forEach(button => button.addEventListener('click', () => {
      const on = document.body.classList.toggle('large48');
      button.setAttribute('aria-pressed', String(on));
      button.setAttribute('aria-label', on ? 'Normale Schrift verwenden' : 'Schrift vergrössern');
      button.textContent = on ? 'A−' : 'A+';
    }));
    $$('[data-print]').forEach(button => button.addEventListener('click', () => window.print()));
    const filter = $('[data-discovery-filter]');
    if (filter) {
      filter.hidden = false;
      let category = 'Alle';
      const cards = $$('.discovery');
      const search = $('#discovery-search');
      function applyFilter() {
        const query = search.value.trim().toLocaleLowerCase('de-CH');
        let shown = 0;
        cards.forEach(card => {
          const match = (category === 'Alle' || card.dataset.category === category) && card.textContent.toLocaleLowerCase('de-CH').includes(query);
          card.hidden = !match;
          if (match) shown++;
        });
        $('#discovery-count').textContent = `${shown} von 20 Angeboten`;
        $('#discovery-empty').hidden = shown !== 0;
        $$('[data-filter]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
      }
      $$('[data-filter]').forEach(button => button.addEventListener('click', () => { category = button.dataset.filter; applyFilter(); }));
      search.addEventListener('input', applyFilter);
      $('[data-reset-filter]').addEventListener('click', () => { category = 'Alle'; search.value = ''; applyFilter(); search.focus(); });
      applyFilter();
    }
    const select = $('#finish-project');
    if (select && globalThis.MediaInfoCatalogue) {
      const items = globalThis.MediaInfoCatalogue.items;
      items.forEach(item => { const option = document.createElement('option'); option.value = item.key; option.textContent = item.title; select.append(option); });
      select.addEventListener('change', () => {
        const item = items.find(item => item.key === select.value), box = $('#finish-coach');
        if (!item) { box.hidden = true; box.replaceChildren(); return; }
        const info = coaching[item.key];
        box.hidden = false;
        box.innerHTML = `<h3>${escape(item.title)}</h3><p class="coach-product"><b>Das gehört laut Projektauftrag dazu</b>${escape(item.product)}</p><h4>Das stellen Sie jetzt fertig</h4><p>${escape(info.next)}</p><h4>So prüfen Sie Ihr Ergebnis selbst</h4><p>${escape(info.test)}</p><details class="help48"><summary>Wenn noch viel fehlt</summary><div><p>${escape(info.rescue)}</p></div></details><details class="help48"><summary>Ein praktischer Tipp</summary><div><p>${escape(info.tip)}</p></div></details><div class="actions"><a class="btn48" href="${escape(item.href)}" target="_blank" rel="noopener">Meinen Projektauftrag öffnen</a><a class="btn48 light" href="#speichern">Hilfe zum Sichern</a></div>`;
      });
    }
    const checks = $$('#finish-checks input');
    checks.forEach(input => input.addEventListener('change', () => {
      const count = checks.filter(input => input.checked).length;
      $('#finish-status').textContent = count === 3 ? 'Alle drei Punkte sind geprüft. Sie können jetzt eines der Zusatzangebote wählen.' : `${count} von 3 Punkten geprüft. Arbeiten Sie die offenen Punkte in Ruhe durch.`;
    }));
    function revealTarget() {
      const id = decodeURIComponent(location.hash.slice(1));
      if (!id) return;
      const target = document.getElementById(id);
      if (!target) return;
      if (target.tagName === 'DETAILS') target.open = true;
      for (let parent = target.parentElement; parent; parent = parent.parentElement) if (parent.tagName === 'DETAILS') parent.open = true;
    }
    window.addEventListener('hashchange', revealTarget);
    revealTarget();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once:true}); else init();
})();
