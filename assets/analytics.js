/**
 * SinoScout™ V4.0 — Zero-cost Analytics Hook (Cloudflare Web Analytics + Microsoft Clarity)
 *
 * Tracks pageviews via Cloudflare Web Analytics, session replays/heatmaps via Microsoft Clarity,
 * AI & syndication referrers (chatgpt.com, perplexity.ai, claude.ai, gemini.google.com, substack, medium, github),
 * and key conversion funnel clicks (Creem checkout, sample dossier, dataset downloads) with zero PII.
 */
(function () {
  var CF_BEACON_TOKEN = '20225d76347f4f378823874bb98d8e02';
  var CLARITY_PROJECT_ID = 'zvui57knce';

  if (CF_BEACON_TOKEN) {
    var cf = document.createElement('script');
    cf.defer = true;
    cf.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    cf.setAttribute('data-cf-beacon', JSON.stringify({ token: CF_BEACON_TOKEN }));
    document.head.appendChild(cf);
  }

  if (CLARITY_PROJECT_ID) {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', CLARITY_PROJECT_ID);
  }

  function clarityTag(key, val) {
    try {
      if (typeof window.clarity === 'function') {
        window.clarity('set', key, val);
      }
    } catch (e) {}
  }

  function clarityEvent(name) {
    try {
      if (typeof window.clarity === 'function') {
        window.clarity('event', name);
      }
    } catch (e) {}
  }

  // Lightweight privacy-safe AI & distribution referrer tagging
  try {
    var ref = (document.referrer || '').toLowerCase();
    var aiHosts = ['chatgpt.com', 'perplexity.ai', 'claude.ai', 'gemini.google.com', 'copilot.microsoft.com', 'bing.com'];
    var distHosts = ['substack.com', 'medium.com', 'github.com', 'news.ycombinator.com', 'saashub.com', 'sourceforge.net', 'alternativeto.net', 'youtube.com', 'linkedin.com'];
    var matched = '';
    var isAi = false;

    for (var i = 0; i < aiHosts.length; i++) {
      if (ref.indexOf(aiHosts[i]) !== -1) {
        matched = aiHosts[i];
        isAi = true;
        break;
      }
    }
    if (!matched) {
      for (var j = 0; j < distHosts.length; j++) {
        if (ref.indexOf(distHosts[j]) !== -1) {
          matched = distHosts[j];
          break;
        }
      }
    }
    if (matched) {
      window.__sinoscoutReferrer = matched;
      clarityTag('traffic_source', matched);
      clarityTag('is_ai_referrer', isAi ? 'yes' : 'no');
    }
  } catch (e) {}

  // Track key funnel clicks (Creem checkout, sample dossier, open dataset downloads, free lead form)
  try {
    document.addEventListener('click', function (ev) {
      var el = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
      if (!el) return;
      var href = (el.getAttribute('href') || '').toLowerCase();
      if (href.indexOf('prod_1tyryqghwda6vrgztfxj8q') !== -1) {
        clarityEvent('click_creem_49_audit');
        clarityEvent('click_creem_checkout');
      } else if (href.indexOf('prod_7hpzbgimjanrqlyliyyfh8') !== -1) {
        clarityEvent('click_creem_199_sourcing');
        clarityEvent('click_creem_checkout');
      } else if (href.indexOf('creem.io/payment') !== -1 || href.indexOf('creem.io/product') !== -1) {
        clarityEvent('click_creem_checkout');
      } else if (href.indexOf('/sample-dossier') !== -1) {
        clarityEvent('click_sample_dossier');
      } else if (href.indexOf('/data/us-china-hts-2026.') !== -1) {
        clarityEvent('click_dataset_download');
      }
    }, { passive: true });
    document.addEventListener('submit', function (ev) {
      var form = ev.target;
      if (form && form.id === 'freeFactoryCheckForm') {
        clarityEvent('submit_free_1688_lead');
      }
    }, { passive: true });
  } catch (e) {}
})();
