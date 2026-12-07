// The download URLs deliberately have no Office extension. Word receives a local
// file with its original extension through the Content-Disposition header.
export const DOWNLOAD_PREFIX = '/download/woche49/';
const MATERIALS = '/assets/week49/materials/';
const MEDIA = '/assets/week49/media/';
const DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';

const documents = [
  'A_Smartphonefotos_Start', 'B_Tagesausflug_Start', 'C_Gericht_Start',
  'D_Zeichnen_Start', 'E_Eigenes_Thema_Start', 'A_Smartphonefotos_Beispiel',
  'W5_Formatierung_pruefen', 'P6_Bildvergleich',
];
const photos = [
  'smartphone-fotografieren', 'smartphone-park', 'bern-aare', 'bern-altstadt',
  'gemuese-wrap', 'wraps', 'zeichnen-bleistifte', 'zeichnen-farbstifte',
];
const routes = new Map();
function register(stem, folder, extension, contentType) {
  const filename = `${stem}.${extension}`;
  const assetPath = folder + filename;
  const resource = {filename, assetPath, contentType};
  routes.set(DOWNLOAD_PREFIX + stem, resource);
  if (extension === 'docx') routes.set(assetPath, resource);
}
documents.forEach(name => register(name, MATERIALS, 'docx', DOCX));
photos.forEach(name => register(name, MEDIA, 'jpg', 'image/jpeg'));

export function week49Download(pathname) {
  return routes.get(pathname);
}
