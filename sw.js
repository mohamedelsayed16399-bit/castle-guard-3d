// مسودة service worker محلية — دورة تطوير ثانية في حلقة 2026-11-30_1359 (مشتقة من قائمة ملفات المصدر الحقيقي، لم تُختبر بالتشغيل)
// المشروع: castle-guard-3d | الكاش: castle-guard-3d-v2 | CORE من لقطة المصدر الحقيقي (sources/castle-guard-3d/) فقط
const CACHE = 'castle-guard-3d-v7';
const PREFIX = 'castle-guard-3d-';
function isOwnCache(k) { return k.startsWith(PREFIX) && k !== CACHE; }
const CORE = ['./', './index.html', './m2a.js', './m2b.js', './m2c.js', './m2d.js', './m2e.js'];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter(isOwnCache).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => { e.respondWith(caches.match(e.request).then((r) => r || fetch(e.request).catch(() => caches.match('./index.html')))); });
// offline fallback: عند فشل الشبكة يُقدَّم index.html من الكاش إن وُجد (offline)
