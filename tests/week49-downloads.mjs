// Exercise the actual Worker entry point, including the old and new URLs.
import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import worker from '../src/worker.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../dist');
const origin = 'https://mediainfolab.com';
const env = {ASSETS: {fetch: async request => {
  const filename = path.join(root, new URL(request.url).pathname);
  const bytes = await fs.readFile(filename);
  return new Response(request.method === 'HEAD' ? null : bytes, {
    headers: {'Content-Length': String(bytes.byteLength), 'ETag': '"asset-hash"'},
  });
}}};
const fetch = (pathname, method = 'GET') => worker.fetch(new Request(origin + pathname, {method}), env);

test('each of the seven DOCX and eight photos downloads with its filename and exact bytes', async () => {
  for (const [folder, ext, mime] of [
    ['materials', '.docx', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'],
    ['media', '.jpg', 'image/jpeg'],
  ]) {
    const dir = path.join(root, 'assets/week49', folder);
    const files = (await fs.readdir(dir)).filter(name => name.endsWith(ext));
    assert.equal(files.length, ext === '.docx' ? 7 : 8);
    for (const name of files) {
      const routes = ['/download/woche49/' + path.basename(name, ext)];
      if (ext === '.docx') routes.push('/assets/week49/materials/' + name);
      const bytes = await fs.readFile(path.join(dir, name));
      for (const route of routes) {
        for (const method of ['GET', 'HEAD']) {
          const response = await fetch(route, method);
          assert.equal(response.status, 200, route);
          assert.equal(response.headers.get('content-disposition'), `attachment; filename="${name}"`);
          assert.equal(response.headers.get('content-type'), mime);
          assert.equal(response.headers.get('content-length'), String(bytes.byteLength));
          assert.equal(response.headers.get('etag'), '"asset-hash"');
          assert.deepEqual(Buffer.from(await response.arrayBuffer()), method === 'HEAD' ? Buffer.alloc(0) : bytes);
        }
      }
    }
  }
});

test('unknown downloads return 404 and valid downloads only accept GET and HEAD', async () => {
  assert.equal((await fetch('/download/woche49/Missing')).status, 404);
  const response = await fetch('/download/woche49/A_Smartphonefotos_Start', 'POST');
  assert.equal(response.status, 405);
  assert.equal(response.headers.get('allow'), 'GET, HEAD');
});

test('material previews and displayed images remain inline', async () => {
  for (const name of ['/assets/week49/materials/Beispiel_Ergebnis.png', '/assets/week49/media/bern-aare.jpg']) {
    assert.equal((await fetch(name)).headers.get('content-disposition'), null);
  }
});

test('revalidating an old direct link also updates its attachment metadata', async () => {
  const url = origin + '/assets/week49/materials/A_Smartphonefotos_Start.docx';
  const request = new Request(url, {headers: {'If-None-Match': '"existing"'}});
  const response = await worker.fetch(request, {ASSETS: {fetch: async assetRequest => {
    assert.equal(assetRequest.headers.get('if-none-match'), '"existing"');
    return new Response(null, {status: 304, headers: {ETag: '"existing"'}});
  }}});
  assert.equal(response.status, 304);
  assert.equal(response.headers.get('content-disposition'), 'attachment; filename="A_Smartphonefotos_Start.docx"');
  assert.equal(response.body, null);
});
