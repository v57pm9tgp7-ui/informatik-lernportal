"""OneDrive setup for the first Word lesson."""


def render_folder():
    return '''<section id="ordner" class="section49 folder49" aria-labelledby="folder-title49">
      <header class="folder-heading49"><p class="eyebrow49">Vor dem Download · Einmal einrichten</p>
      <h2 id="folder-title49">Ihren Wochenordner anlegen</h2>
      <p>In Ihrem eigenen Schul-OneDrive sammeln Sie die Word-Datei und das Bild für diese Woche.</p></header>
      <div class="folder-layout49"><figure class="folder-map49">
        <figcaption>So gehören die Ordner ineinander</figcaption>
        <ol class="folder-tree49" aria-label="Ordner vom Schul-OneDrive bis zum Ziel">
          <li><span class="folder-symbol49 cloud49" aria-hidden="true">☁</span><strong>Ihr Schul-OneDrive</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Informatik</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Textverarbeitung</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Woche 49</strong></li>
        </ol><p>Hier liegen später Ihr <b>Word-Dokument</b> und Ihre <b>Bilddatei</b>.</p>
      </figure><div class="folder-instructions49">
        <h3>Im Datei-Explorer von Windows</h3>
        <ol class="folder-actions49">
          <li><b>Schul-OneDrive öffnen</b><p>Drücken Sie <kbd>Windows</kbd> + <kbd>E</kbd>. Klicken Sie links auf Ihr Schul-OneDrive, zum Beispiel <strong>OneDrive – EDUBERN</strong>.</p>
            <a class="folder-alt49" href="#ordner-online">Ich sehe mein Schul-OneDrive hier nicht.</a></li>
          <li><b>«Informatik» suchen</b><p>Gibt es den Ordner schon? Öffnen Sie ihn. Fehlt er, wählen Sie <strong>Neu › Ordner</strong>, tippen <strong>Informatik</strong> und drücken <kbd>Enter</kbd>. Öffnen Sie den neuen Ordner mit einem Doppelklick.</p></li>
          <li><b>Zwei Ebenen tiefer gehen</b><p>In <strong>Informatik</strong> erstellen oder öffnen Sie <strong>Textverarbeitung</strong>. Erst darin erstellen oder öffnen Sie <strong>Woche 49</strong>.</p></li>
        </ol>
      </div></div>
      <details id="ordner-online" class="help49 folder-web49"><summary>Mein Schul-OneDrive fehlt im Datei-Explorer</summary><div>
        <h3>Ordner im Schul-OneDrive online anlegen</h3><ol>
          <li>Öffnen Sie <a href="https://www.microsoft365.com/" target="_blank" rel="noopener noreferrer">Microsoft 365</a> mit Ihrer Schulmail. Wählen Sie im App-Menü <b>OneDrive</b> und dann <b>Meine Dateien</b>. Bei mehreren Konten prüfen Sie oben rechts die Mailadresse.</li>
          <li>Öffnen Sie <b>Informatik</b>. Fehlt der Ordner, wählen Sie <b>Neu</b> bzw. <b>Neu hinzufügen</b> und dann <b>Ordner</b>, tippen <b>Informatik</b> und klicken auf <b>Erstellen</b>. Öffnen Sie den Ordner.</li>
          <li>Gehen Sie darin genauso für <b>Textverarbeitung</b> vor. Öffnen Sie diesen Ordner. Erstellen oder öffnen Sie darin <b>Woche 49</b>. Lassen Sie das Fenster für den Upload offen.</li>
        </ol>
        <details><summary>Wie arbeite ich danach in der Word-App?</summary><div><ol>
          <li>Laden Sie die Startdatei und ein Bild bei Ihrem Thema herunter. Öffnen Sie die DOCX aus <b>Downloads</b> mit der rechten Maustaste über <b>Öffnen mit › Word</b>.</li>
          <li>Wählen Sie in der Word-App <b>Datei › Speichern unter</b> oder <b>Kopie speichern</b>. <img class="folder-shot49" src="assets/week49/visual/word-speichern-unter.png" alt="Ausschnitt aus der Word-App der Schule. Speichern unter steht direkt unter Speichern." width="224" height="120" loading="lazy"> Öffnen Sie Ihr <b>Schul-OneDrive › Informatik › Textverarbeitung › Woche 49</b>. Speichern Sie die Arbeitskopie mit Ihrem Namen. Laden Sie das Bild im geöffneten OneDrive-Wochenordner über <b>Dateien hochladen</b> hoch. Für das Einfügen in P5 verwenden Sie das Bild aus Downloads.</li>
          <li>Auch in Word fehlt Ihr Schul-OneDrive? Speichern Sie die benannte DOCX zunächst auf dem PC. Laden Sie sie in den online geöffneten Ordner <b>Woche 49</b> hoch. Arbeiten Sie in derselben lokalen Datei weiter. Nach Ihrer letzten Änderung speichern und schliessen Sie die DOCX und laden sie <b>unter demselben Namen nochmals hoch</b>. Bestätigen Sie bei Ihrer eigenen älteren Kopie <b>Ersetzen</b>. Prüfen Sie den Namen und die Änderungszeit im Wochenordner. Verwenden Sie dort dieselbe Ablage auch für Ihre Wahlaufgaben.</li>
        </ol></div></details><p class="small49"><a href="https://support.microsoft.com/de-de/onedrive/store-your-work-files-on-onedrive" target="_blank" rel="noopener noreferrer">Microsoft-Hilfe zum Schul-OneDrive im Datei-Explorer</a></p>
      </div></details>
      <div class="folder-check49"><b>Woran erkennen Sie den richtigen Ordner?</b><p>Öffnen Sie <strong>Woche 49</strong>. In der Pfadleiste oben müssen <strong>Informatik › Textverarbeitung › Woche 49</strong> aufeinander folgen. Der Ordner darf jetzt noch leer sein.</p><label><input type="checkbox" data-check="folder-ready"><span>Mein Wochenordner ist bereit.</span></label></div>
      <div class="actions49"><a class="button49" href="#thema">Weiter zur Themenwahl</a></div>
    </section>'''
