/* AnLAB — Google Analytics / Tag Manager, dùng chung cho mọi trang.
   Chỉ cần sửa GA_ID bên dưới: ID dạng G-XXXXXXXXXX (gtag.js) hoặc GTM-XXXXXXX (Tag Manager).
   Để nguyên G-XXXXXXXXXX thì file này không làm gì. Chỉ đếm khi truy cập từ anlabstudio.org. */
(function () {
  var GA_ID = 'G-NSPLFKW6ND';
  if (!/^(G|GTM)-[A-Z0-9]{6,}$/.test(GA_ID) || GA_ID === 'G-XXXXXXXXXX') return;
  if (!/(^|\.)anlabstudio\.org$/.test(location.hostname)) return;
  window.dataLayer = window.dataLayer || [];
  var s = document.createElement('script');
  s.async = true;
  if (GA_ID.indexOf('GTM-') === 0) {
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(GA_ID);
  } else {
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
  }
  document.head.appendChild(s);
})();
