import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {serveWorkshopDownload} from '../src/workshop-downloads.mjs';

const args = process.argv.slice(2);
const valueAfter = (flag, fallback) => {
  const index = args.indexOf(flag);
  return index >= 0 && args[index + 1] ? args[index + 1] : fallback;
};
const port = Number(valueAfter('--port', '4173'));
const host = valueAfter('--host', '127.0.0.1');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../dist');
const types = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
  '.json': 'application/json; charset=utf-8', '.pdf': 'application/pdf', '.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
};
async function readAsset(request) {
  const pathname = decodeURIComponent(new URL(request.url).pathname);
  const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
  const file = path.resolve(root, relative);
  if (!file.startsWith(root + path.sep)) return new Response(null, {status: 404});
  const info = await fs.stat(file);
  if (!info.isFile()) return new Response(null, {status: 404});
  const body = request.method === 'HEAD' ? null : await fs.readFile(file);
  return new Response(body, {headers: {
    'Content-Type': types[path.extname(file)] || 'application/octet-stream',
    'Cache-Control': 'no-store', 'Content-Length': String(info.size),
  }});
}

http.createServer(async (incoming, outgoing) => {
  try {
    const url = new URL(incoming.url, 'http://localhost');
    const request = new Request(url, {method: incoming.method});
    const response = await serveWorkshopDownload(request, {fetch: readAsset}, url.pathname) || await readAsset(request);
    outgoing.writeHead(response.status, Object.fromEntries(response.headers));
    outgoing.end(Buffer.from(await response.arrayBuffer()));
  } catch {
    outgoing.writeHead(404, {'Content-Type': 'text/plain; charset=utf-8'});
    outgoing.end('Nicht gefunden');
  }
}).listen(port, host, () => console.log(`Lernportal bereit auf http://${host}:${port}`));
