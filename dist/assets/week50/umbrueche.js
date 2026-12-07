// Compare the same insertion point with three real Word editing operations.
class WordBreakExample extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({ mode: 'open' });
    root.innerHTML = `
      <style>
        :host {display:block;margin:.8rem 0;font:inherit;color:#172f39}
        fieldset {margin:0;padding:0;border:0;min-width:0}
        legend {font-weight:650;padding:0;margin-bottom:.5rem}
        .choices {display:flex;flex-wrap:wrap;gap:.4rem}
        label {display:inline-flex;align-items:center;gap:.35rem;cursor:pointer}
        .choices label {border:1px solid #91a9ac;border-radius:.5rem;padding:.4rem .65rem;line-height:1.6;background:white}
        label:has(input:checked) {border-color:#106e66;background:#e3f3ee}
        label:has(input:focus-visible) {outline:3px solid #185f93;outline-offset:2px}
        input {accent-color:#176c63;margin:0}
        .switch {font-size:.94em;margin:.65rem 0}
        .workspace {background:#e7eced;border:1px solid #b7c7c8;border-radius:.5rem;padding:.65rem;display:grid;gap:.65rem}
        .paper {background:#fff;padding:1rem 1.15rem;font:1rem/1.35 Aptos,Calibri,Arial,sans-serif;border:1px solid #cbd4d7;box-shadow:0 1px 2px #182b3320}
        .paper p {margin:0;min-height:1.35em}
        .paper p+p {margin-top:.5rem}
        .mark {color:#176783;font-weight:600;padding-left:.12em}
        .workspace.hide-marks .mark {visibility:hidden}
        .page-label {font-size:.72em;letter-spacing:.02em;text-align:right;color:#526971;margin-bottom:.55rem}
        .why {margin:.65rem 0 0;font-size:.96em}
      </style>
      <fieldset>
        <legend>Der Cursor steht nach «Mira Beispiel». Wählen Sie, was dort passiert.</legend>
        <div class="choices">
          <label><input type="radio" name="break" value="line" checked>Shift + Enter</label>
          <label><input type="radio" name="break" value="para">Enter</label>
          <label><input type="radio" name="break" value="page">Ctrl + Enter</label>
        </div>
      </fieldset>
      <label class="switch"><input type="checkbox" checked>Formatierungszeichen anzeigen ¶</label>
      <div class="workspace" aria-label="Vereinfachte Dokumentansicht"></div>
      <p class="why" aria-live="polite"></p>`;
    const workspace = root.querySelector('.workspace');
    const why = root.querySelector('.why');
    const explanations = {
      line: 'Die Strasse steht auf der nächsten Zeile. Alle drei Adresszeilen gehören zu einem Absatz. Erst nach «3000 Bern» steht ein ¶.',
      para: 'Nach dem Namen beginnt ein zweiter Absatz. In diesem Beispiel ist ein Absatzabstand eingestellt. Deshalb entsteht dort eine Lücke.',
      page: 'Die Strasse beginnt auf Seite 2. Verwenden Sie den Seitenumbruch, wenn ein neuer Dokumentteil auf der nächsten Seite beginnen soll.'
    };
    const mark = symbol => '<span class="mark" aria-hidden="true">' + symbol + '</span>';
    const lines = 'Lindenweg 8' + mark('↵') + '<br>3000 Bern' + mark('¶');
    const name = 'Mira Beispiel';
    const page = (number, body) => '<div class="paper"><div class="page-label">Seite ' + number + '</div>' + body + '</div>';
    const drawings = {
      line: page(1, '<p>' + name + mark('↵') + '<br>' + lines + '</p>'),
      para: page(1, '<p>' + name + mark('¶') + '</p><p>' + lines + '</p>'),
      page: page(1, '<p>' + name + '</p>') + page(2, '<p>' + lines + '</p>')
    };
    function render() {
      const value = root.querySelector('input[type=radio]:checked').value;
      workspace.innerHTML = drawings[value];
      workspace.classList.toggle('hide-marks', !root.querySelector('input[type=checkbox]').checked);
      why.textContent = explanations[value];
    }
    root.addEventListener('change', render);
    render();
  }
}
customElements.define('w50-umbrueche', WordBreakExample);
