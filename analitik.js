/* Aisel x Nursel: onaylı ölçüm (Meta Pixel + Google Analytics 4)
 * Ziyaretçi "Kabul et" demeden hiçbir ölçüm kodu yüklenmez.
 * Kimlikleri değiştirmek için yalnızca aşağıdaki iki satırı düzenle. */
(() => {
  'use strict';
  const META_PIXEL_ID = 'META_PIXEL_ID_BURAYA';
  const GA4_ID = 'GA4_ID_BURAYA';

  const STORAGE_KEY = 'axn-olcum-onayi'; // 'evet' | 'hayir'
  const ENROLL_HOST = 'mytentary.com';
  let loaded = false;

  const texts = {
    tr: { msg: 'Reklamlarımın işe yarayıp yaramadığını görmek için Meta ve Google ölçüm çerezlerini kullanmak istiyorum. Onay vermezsen hiçbiri çalışmaz.', yes: 'Kabul et', no: 'Reddet' },
    en: { msg: 'I’d like to use Meta and Google measurement cookies to see whether my ads work. Nothing runs unless you agree.', yes: 'Accept', no: 'Decline' },
    de: { msg: 'Ich möchte Mess-Cookies von Meta und Google nutzen, um zu sehen, ob meine Anzeigen wirken. Ohne deine Zustimmung läuft nichts davon.', yes: 'Akzeptieren', no: 'Ablehnen' },
    ar: { msg: 'أودّ استخدام ملفات تعريف الارتباط الخاصة بالقياس من ميتا وجوجل لمعرفة مدى فاعلية إعلاناتي. لن يعمل أيٌّ منها دون موافقتك.', yes: 'قبول', no: 'رفض' }
  };

  const getChoice = () => { try { return localStorage.getItem(STORAGE_KEY); } catch (_) { return null; } };
  const setChoice = v => { try { localStorage.setItem(STORAGE_KEY, v); } catch (_) {} };
  const validId = id => id && !/BURAYA$/.test(id);

  function loadTrackers() {
    if (loaded) return;
    loaded = true;
    if (validId(GA4_ID)) {
      const s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA4_ID);
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag('js', new Date());
      window.gtag('config', GA4_ID);
    }
    if (validId(META_PIXEL_ID)) {
      /* Meta'nın resmî temel kodu */
      !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
      n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
      n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
      t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
      document,'script','https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', META_PIXEL_ID);
      window.fbq('track', 'PageView');
    }
  }

  /* Kayıt linkine tıklama: Meta'da "Lead", GA4'te "kayit_tiklama" */
  document.addEventListener('click', event => {
    if (!loaded) return;
    const link = event.target.closest && event.target.closest('a[href]');
    if (!link) return;
    let url;
    try { url = new URL(link.href); } catch (_) { return; }
    if (!url.hostname.endsWith(ENROLL_HOST)) return;
    const label = (link.textContent || '').replace(/\s+/g, ' ').replace('↗', '').trim();
    if (window.fbq) window.fbq('track', 'Lead', { content_name: label });
    if (window.gtag) window.gtag('event', 'kayit_tiklama', {
      link_text: label,
      link_url: url.origin + url.pathname,
      utm_campaign: url.searchParams.get('utm_campaign') || '',
      transport_type: 'beacon'
    });
  }, true);

  function showBanner() {
    if (document.getElementById('olcum-bandi')) return;
    const lang = texts[document.documentElement.lang] ? document.documentElement.lang : 'tr';
    const t = texts[lang];
    const bar = document.createElement('div');
    bar.id = 'olcum-bandi';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', t.msg);
    bar.dir = lang === 'ar' ? 'rtl' : 'ltr';
    bar.style.cssText = 'position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:50;max-width:640px;margin:0 auto;background:#19382d;color:#f6f2ea;border-radius:16px;padding:16px 18px;box-shadow:0 10px 30px #0003;font-size:15px;line-height:1.45;display:flex;flex-wrap:wrap;gap:12px;align-items:center';
    const p = document.createElement('p');
    p.textContent = t.msg;
    p.style.cssText = 'margin:0;flex:1 1 260px';
    const btns = document.createElement('div');
    btns.style.cssText = 'display:flex;gap:8px';
    const mk = (label, primary) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = label;
      b.style.cssText = 'cursor:pointer;border-radius:999px;padding:9px 16px;font:inherit;font-weight:600;border:1px solid #f6f2ea;' +
        (primary ? 'background:#f6f2ea;color:#19382d' : 'background:transparent;color:#f6f2ea');
      return b;
    };
    const yes = mk(t.yes, true);
    const no = mk(t.no, false);
    yes.addEventListener('click', () => { setChoice('evet'); bar.remove(); loadTrackers(); });
    no.addEventListener('click', () => { setChoice('hayir'); bar.remove(); });
    btns.append(no, yes);
    bar.append(p, btns);
    document.body.appendChild(bar);
  }

  /* Footer'daki "Çerez tercihim" bağlantısı bandı yeniden açar */
  document.addEventListener('click', event => {
    const opener = event.target.closest && event.target.closest('[data-olcum-ayar]');
    if (!opener) return;
    event.preventDefault();
    const wasOn = getChoice() === 'evet';
    try { localStorage.removeItem(STORAGE_KEY); } catch (_) {}
    if (wasOn) { location.reload(); return; } // yüklenmiş kodu kaldırmak için sayfa yenilenir
    showBanner();
  });

  const start = () => {
    const choice = getChoice();
    if (choice === 'evet') loadTrackers();
    else if (choice !== 'hayir') showBanner();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
