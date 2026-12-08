// Start the development server before running this browser check.
import {strict as assert} from 'node:assert';
import {createRequire} from 'node:module';
import path from 'node:path';

const require = createRequire(import.meta.url);
const modules = process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES;
const {chromium} = require(modules ? path.join(modules, 'playwright') : 'playwright');
const browser = await chromium.launch({headless: true, executablePath: process.env.CHROMIUM_EXECUTABLE});
const url = process.env.PORTAL_TEST_URL || 'http://127.0.0.1:4173';
try {
  const page = await browser.newPage({viewport: {width: 1280, height: 800}});
  await page.route('**/api/**', route => route.fulfill({json: {}}));
  await page.goto(url + '/index.html');
  await page.locator('#student-access-email').fill('test@stud.bffbern.ch');
  await page.locator('.student-access-form button').click();
  await page.locator('.hero-week a[href="#woche-50"]').click();
  await page.locator('#week50-title').waitFor();
  assert.equal(await page.locator('[data-week50-task]').count(), 13);
  assert.equal(await page.locator('[data-week50-next]').getAttribute('href'), 'woche50.html#start');
  const state = {last: 'P2', tasks: {P1: {started: true, done: true}, P2: {started: true, done: false}}};
  async function updateState(value) {
    await page.evaluate(state => {
      localStorage.setItem('mediainfolab_w50_v1:test@stud.bffbern.ch', JSON.stringify(state));
      window.dispatchEvent(new Event('w50-progress'));
    }, value);
  }
  await updateState(state);
  const status = id => page.locator(`[data-week50-task="${id}"] [data-week50-status]`).textContent();
  assert.equal(await status('P1'), 'Früher geprüft');
  assert.equal(await status('P2'), 'Begonnen');
  assert.equal(await status('P3'), 'Offen');
  assert.equal(await page.locator('[data-week50-next]').getAttribute('href'), 'woche50.html#P2');
  assert.equal(await page.locator('[data-week50-group="required"]').textContent(), '1 von 7 geprüft');

  state.tasks.P2 = {started: true, revision: 2, block: 1, stepTotal: 3, completedSteps: [0]};
  await updateState(state);
  const p2row = page.locator('[data-week50-task="P2"]');
  assert.equal(await p2row.locator('.week50-step-count').textContent(), '1 von 3 Schritten abgehakt');
  assert.equal(await page.locator('[data-week50-next]').getAttribute('href'), 'woche50.html#P2/2');
  assert.equal(await page.locator('[data-week50-next]').textContent(), 'Weiter in P2 · Schritt 2');

  for (let i = 1; i <= 7; i++) state.tasks['P' + i] = {started: true, done: true};
  await updateState(state);
  assert.equal(await page.locator('[data-week50-next]').getAttribute('href'), 'woche50.html#wahl');
  await page.locator('[data-view="woche-50"] .back-link').click();
  assert.equal(await page.locator('[data-week50-count]').textContent(), '7 von 7 Pflichtaufgaben geprüft');
  await page.locator('a.week-open[href="#woche-49"]').click();
  await page.locator('#week49-title').waitFor();
  assert.equal(await page.locator('[data-word49-board] [data-wb49-row]').count(), 13);
  await page.goto(url + '/index.html#woche-50');
  await page.setViewportSize({width: 375, height: 700});
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), true);
  assert.equal(await page.locator('[data-week50-task="P7"]').getAttribute('href'), 'woche50.html#P7');

  await page.locator('.student-access-logout').click();
  await page.locator('#student-access-email').fill('andere@stud.bffbern.ch');
  await page.locator('.student-access-form button').click();
  assert.equal(await status('P1'), 'Offen');
  assert.equal(await page.locator('.week50-step-count').count(), 0);
  assert.equal(await page.locator('[data-week50-group="required"]').textContent(), '0 von 7 geprüft');
  console.log('Woche 50: Startseite, Archiv, Schulkonten, dreizehn Aufträge und mobile Ansicht geprüft.');
} finally {
  await browser.close();
}
