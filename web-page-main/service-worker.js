
// License updates must not reuse the previous shell and terms cache.
const CACHE_NAME = 'ufi_tools_sw_cache_v7__SW_VERSION__';

const PRECACHE = [
  '/', '/index.html', '/licenses.html', '/manifest.json', '/favicon.webp',
  '/style/style.css',
  '/script/polyfill.min.js', '/script/requests.js',
  '/script/lib/crypto.js', '/script/lib/sortable.js',
  '/script/lib/filesaver.js', '/script/lib/chart.js',
  '/script/draglist.js', '/script/i18n.js', '/script/utils.js',
  '/script/theme.js', '/script/charts.js', '/script/main.js',
  // filemanager.js 不预缓存: 按需加载(首次进"上传文件管理"才拉取), 之后由 fetch 处理器缓存。
  '/icons/icon-192.webp', '/icons/icon-512.webp'
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache =>
      // 逐个缓存: 单个文件 404 不会导致整个安装失败
      Promise.all(PRECACHE.map(url =>
        cache.add(url).catch(err => console.warn('[SW] 预缓存跳过', url, err))
      ))
    )
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(names => Promise.all(names.filter(n => n !== CACHE_NAME).map(n => caches.delete(n))))
      .then(() => self.clients.claim())
  );
});

// 判断是否为可缓存的同源静态资源
function isStaticAsset(url) {
  if (url.origin !== self.location.origin) return false;
  const p = url.pathname;
  if (p === '/' || p === '/index.html' || p === '/licenses.html' || p === '/manifest.json' || p === '/favicon.webp') return true;
  return /^\/(script|style|icons)\//.test(p);
}

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (!isStaticAsset(url)) return; // API 等非静态请求: 不拦截, 走正常网络

  event.respondWith(
    caches.match(req).then(cached => {
      if (cached) return cached; // 缓存优先
      return fetch(req).then(resp => {
        if (resp && resp.status === 200 && resp.type === 'basic') {
          const copy = resp.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(req, copy)).catch(() => {});
        }
        return resp;
      });
    })
  );
});
