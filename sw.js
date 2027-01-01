// Around DC service worker: lets the app open offline and install on phones.
// The page and data files are fetched fresh when online and fall back to the saved copy offline.
// Images are served from the cache first. Change VERSION to clear old caches.
const VERSION = 'around-dc-v1';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest', 'assets/hero.jpg',
  'assets/icons/icon-192.png', 'assets/icons/icon-512.png',
  'data/events.json', 'data/food.json', 'data/shops.json', 'data/basemap.json'
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (e.request.mode === 'navigate' || /\.(json|html|webmanifest)$/.test(url.pathname) || url.pathname.endsWith('/')) {
    // Network first, so updates and new picks show up; cached copy when offline.
    e.respondWith(fetch(e.request).then(r => {
      if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
      return r;
    }).catch(() => caches.match(e.request).then(r => r || Response.error())));
    return;
  }
  // Cache first for images and other static files.
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
    return res;
  })));
});
