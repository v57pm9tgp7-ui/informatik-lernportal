import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import worker from '../src/worker.js';

const dist = fileURLToPath(new URL('../dist/', import.meta.url));
const dir = '/assets/week50/material/';
const env = {ASSETS: {fetch: async request => {
  const bytes = await fs.readFile(path.join(dist, new URL(request.url).pathname));
  return new Response(request.method === 'HEAD' ? null : bytes, {
    headers: {'Content-Length': String(bytes.byteLength)},
  });
}}};
const load = (pathname, method = 'GET') => worker.fetch(new Request('https://mediainfolab.com' + pathname, {method}), env);

test('week 50 downloads serve the original file under its correct name', async () => {
  const names = (await fs.readdir(path.join(dist, dir))).filter(name => /\.(docx|pdf)$/.test(name));
  assert.equal(names.filter(name => name.endsWith('.docx')).length, 6);
  assert.equal(names.filter(name => name.endsWith('.pdf')).length, 4);
  for (const name of names) {
    const ext = path.extname(name);
    const entry = '/download/woche50/' + path.basename(name, ext);
    const routes = ext === '.docx' ? [entry, dir + name] : [entry];
    const mime = ext === '.pdf' ? 'application/pdf' : 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';
    const bytes = await fs.readFile(path.join(dist, dir, name));
    for (const route of routes) {
      for (const method of ['GET', 'HEAD']) {
        const response = await load(route, method);
        assert.equal(response.status, 200, route);
        assert.equal(response.headers.get('Content-Type'), mime, route);
        assert.equal(response.headers.get('Content-Disposition'), `attachment; filename="${name}"`, route);
        assert.equal(response.headers.get('Content-Length'), String(bytes.byteLength), route);
        assert.deepEqual(Buffer.from(await response.arrayBuffer()), method === 'HEAD' ? Buffer.alloc(0) : bytes);
      }
    }
    if (ext === '.pdf') assert.equal((await load(dir + name)).headers.get('Content-Disposition'), null);
  }
});

test('unknown week 50 materials return 404 and downloads only accept reading requests', async () => {
  assert.equal((await load('/download/woche50/Falsch')).status, 404);
  const response = await load('/download/woche50/Layout_Start', 'POST');
  assert.equal(response.status, 405);
  assert.equal(response.headers.get('Allow'), 'GET, HEAD');
});
