// تثبيت PWA + تسجيل Service Worker — حزمة محلية (مسودة، لم تُختبر في متصفح)
// الاستخدام: <script src="./install.js" defer></script> + زر #pwa-install-btn في الصفحة
(function () {
  'use strict';
  // أنماط افتراضية لزر التثبيت لو الصفحة مش موفّرة ستايل
  (function () {
    if (document.getElementById('pwa-install-css')) return;
    var st = document.createElement('style');
    st.id = 'pwa-install-css';
    st.textContent = '#pwa-install-btn{display:flex;align-items:center;justify-content:center;gap:8px;width:max-content;max-width:calc(100% - 32px);min-height:46px;margin:16px auto;padding:0 22px;border:1px solid rgba(255,208,112,.5);border-radius:999px;background:linear-gradient(180deg,rgba(32,42,68,.98),rgba(18,24,40,.98));color:#ffd166;font:800 14px/1.2 system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;letter-spacing:.2px;box-shadow:0 8px 22px rgba(0,0,0,.4);cursor:pointer}#pwa-install-btn[hidden]{display:none}#pwa-install-help{margin:12px auto;max-width:560px;padding:12px 14px;border-radius:14px;background:rgba(18,24,40,.96);color:#e8eefc;font:600 13px/1.7 system-ui,Tahoma,sans-serif;text-align:center}#pwa-install-help[hidden]{display:none}';
    document.head.appendChild(st);
  })();
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('./sw.js').catch(function (err) {
        console.warn('SW register failed:', err);
      });
    });
  }
  var deferred = null;
  var btn = document.getElementById('pwa-install-btn');
  var help = document.getElementById('pwa-install-help');
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault();
    deferred = e;
    if (btn) btn.hidden = false;
  });
  window.addEventListener('appinstalled', function () {
    deferred = null;
    if (btn) btn.hidden = true;
    if (help) help.hidden = true;
  });
  if (btn) {
    btn.addEventListener('click', function () {
      if (deferred) {
        deferred.prompt();
        deferred.userChoice.then(function () { deferred = null; btn.hidden = true; });
      } else if (help) {
        help.hidden = false; // تعليمات يدوية عند غياب حدث التثبيت
      }
    });
  }
})();
