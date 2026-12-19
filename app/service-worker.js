const CACHE_PREFIX = "kiro-storm-fields-";
const CACHE_NAME = CACHE_PREFIX + "v57-qa-appfix";
const APP_FILES = [
  "./",
  "./index.html",
  "./anime-score.js",
  "./manifest.webmanifest",
  "./icons/kiro-app-icon.svg",
  "./icons/kiro-192.png",
  "./icons/kiro-512.png"
];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(APP_FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  // Do not remove unrelated games' or apps' caches on the same origin.
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key.startsWith(CACHE_PREFIX) && key !== CACHE_NAME).map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
async function cachedWrite(cache, key, response) {
  if (cache && response.ok) {
    try { await cache.put(key, response.clone()); } catch (_) { /* Storage may be full; still serve the fetched response. */ }
  }
  return response;
}
self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET" || new URL(request.url).origin !== self.location.origin) return;
  if (request.mode === "navigate") {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME).catch(() => null);
      try {
        return await cachedWrite(cache, "./index.html", await fetch(request, {cache:"no-store"}));
      } catch (_) {
        return (await cache?.match(request)) || (await cache?.match("./index.html")) || Response.error();
      }
    })());
    return;
  }
  // Cached assets are already versioned at install. Avoid an unhandled failed
  // background fetch on an offline device when a cached response is available.
  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME).catch(() => null);
    const cached = await cache?.match(request);
    if (cached) return cached;
    try { return await cachedWrite(cache, request, await fetch(request)); }
    catch (_) { return Response.error(); }
  })());
});
