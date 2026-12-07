import {DOWNLOAD_PREFIX as WEEK49, week49Download} from './week49-downloads.mjs';

const WEEK50 = '/download/woche50/';
const WEEK50_MATERIAL = '/assets/week50/material/';
const docxType = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';
const files = [
  'Wordhilfe_Start.docx', 'Stundenplan_Start.docx', 'Layout_Start.docx',
  'wahl-Infoblatt_Start.docx', 'Versionstest_Start.docx', 'Versionstest_Stand2.docx', 'Wordhilfe_Muster.pdf',
  'Stundenplan_Muster.pdf', 'Layout_A4_Quer.pdf', 'Layout_A3_Quer.pdf',
];

const week50 = new Map();
for (const filename of files) {
  const stem = filename.slice(0, filename.lastIndexOf('.'));
  const docx = filename.endsWith('.docx');
  const assetPath = WEEK50_MATERIAL + filename;
  const file = {filename, assetPath, contentType: docx ? docxType : 'application/pdf'};
  week50.set(WEEK50 + stem, file);
  // The lesson links to the ordinary PDF URL for its full-size preview.
  if (docx) week50.set(assetPath, file);
}

export function isWorkshopDownloadUrl(pathname) {
  return pathname.startsWith(WEEK49) || pathname.startsWith(WEEK50);
}

export function workshopDownload(pathname) {
  return week50.get(pathname) || week49Download(pathname);
}

export async function serveWorkshopDownload(request, assets, pathname) {
  const file = workshopDownload(pathname);
  if (!file) {
    return isWorkshopDownloadUrl(pathname)
      ? new Response('Download nicht gefunden.', {status: 404})
      : null;
  }
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return new Response(null, {status: 405, headers: {Allow: 'GET, HEAD'}});
  }
  const url = new URL(file.assetPath, request.url);
  const asset = await assets.fetch(new Request(url, {method: request.method, headers: request.headers}));
  // Retain download metadata when a browser revalidates an older cached link.
  if (!asset.ok && asset.status !== 304) return asset;
  const headers = new Headers(asset.headers);
  headers.set('Content-Type', file.contentType);
  headers.set('Content-Disposition', `attachment; filename="${file.filename}"`);
  headers.set('X-Content-Type-Options', 'nosniff');
  return new Response(request.method === 'HEAD' ? null : asset.body, {
    status: asset.status, headers,
  });
}
