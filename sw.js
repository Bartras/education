// Augmenter le numéro de CACHE à chaque modification publiée, celui de VOIX seulement si les phrases sont réenregistrées.
const PREFIXE = 'escargot-', CACHE = PREFIXE + 'v18', VOIX = PREFIXE + 'voix-3';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'fonts/andika-latin-400-normal.woff2', 'fonts/andika-latin-700-normal.woff2',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png'];
// `reload` / `no-cache` : on contourne le cache HTTP de GitHub Pages (10 min) pour ne jamais servir une ancienne version.
self.addEventListener('install', e => e.waitUntil(
  caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache: 'reload'})))).then(() => self.skipWaiting())));
// Les caches sont communs à tous les sites bartras.github.io : on n'efface que les nôtres.
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(PREFIXE) && k !== CACHE && k !== VOIX).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope) || e.request.url.includes('/essais/')) return;
  if (e.request.url.endsWith('.mp3')) {
    // Les phrases ne changent pas : gardées sur l'appareil dès la première écoute.
    e.respondWith(caches.open(VOIX).then(async c => {
      const deja = await c.match(e.request.url);
      if (deja) return deja;
      const r = await fetch(e.request.url, {cache: 'no-cache'});
      if (r.ok) await c.put(e.request.url, r.clone());
      return r;
    }));
    return;
  }
  e.respondWith(
    fetch(e.request.url, {cache: 'no-cache'}).then(r => {
      if (r.ok) { const cp = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request.url, cp))); }
      return r;
    }).catch(() => caches.open(CACHE).then(c => c.match(e.request.url, {ignoreSearch: true}))));
});
