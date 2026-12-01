"""Prepare the personal school OneDrive folder in the browser."""

def render_folder():
    return '''<section id="ordner" class="section49 folder49" aria-labelledby="folder-title49">
      <header class="folder-heading49"><p class="eyebrow49">Vorbereitung · Schul-OneDrive im Browser</p>
      <h2 id="folder-title49">Ihren Wochenordner öffnen</h2><p>In diesen Ordner laden Sie später Ihre Word-Datei und Ihre Bilder. Lassen Sie OneDrive in einem eigenen Tab offen.</p></header>
      <div class="folder-layout49"><figure class="folder-map49"><figcaption>Ihr Speicherort</figcaption>
        <ol class="folder-tree49" aria-label="Ordner vom Schul-OneDrive bis zum Ziel">
          <li><span class="folder-symbol49 cloud49" aria-hidden="true">☁</span><strong>Schul-OneDrive · Meine Dateien</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Informatik</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Textverarbeitung</strong></li>
          <li><span class="folder-symbol49" aria-hidden="true"></span><strong>Woche 49</strong></li></ol></figure>
        <div class="folder-instructions49"><h3>So gehen Sie vor</h3><ol class="folder-actions49">
          <li><b>Mit dem Schulkonto öffnen</b><p>Öffnen Sie <a href="https://www.microsoft365.com/" target="_blank" rel="noopener noreferrer">microsoft365.com</a>. Melden Sie sich mit Ihrer Schulmail an. Öffnen Sie im App-Menü (neun Punkte oder «Apps») <strong>OneDrive</strong> und links <strong>Meine Dateien</strong>.</p></li>
          <li><b>«Informatik» öffnen oder erstellen</b><p>Klicken Sie auf den Ordnernamen. Fehlt der Ordner, wählen Sie <strong>Neu hinzufügen › Ordner</strong> (in manchen Ansichten <strong>Neu › Ordner</strong>). Geben Sie <strong>Informatik</strong> ein, klicken Sie auf <strong>Erstellen</strong> und öffnen Sie den neuen Ordner.</p></li>
          <li><b>Zwei Ordner weitergehen</b><p>Öffnen oder erstellen Sie in «Informatik» den Ordner <strong>Textverarbeitung</strong>. Öffnen oder erstellen Sie darin <strong>Woche 49</strong>.</p></li></ol></div></div>
      <details id="ordner-online" class="help49"><summary>Ich sehe andere Dateien oder finde den Ordner nicht.</summary><div>Prüfen Sie oben rechts im Profil Ihre Schulmail. Wählen Sie links «Meine Dateien» und folgen Sie dem Ordnerweg oben noch einmal.</div></details>
      <div class="folder-check49"><b>Bin ich am richtigen Ort?</b><p>Oben in OneDrive endet der Pfad mit <strong>Informatik › Textverarbeitung › Woche 49</strong>. Der Ordner darf noch leer sein.</p><label><input type="checkbox" data-check="folder-ready"><span>Mein Wochenordner ist geöffnet.</span></label></div>
      <div class="actions49"><a class="button49" href="#thema">Weiter zur Themenwahl</a><a class="button49 quiet" href="#P1">Dateien schon geladen? Zurück zu P1</a></div></section>'''
