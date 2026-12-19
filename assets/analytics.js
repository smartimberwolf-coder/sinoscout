/**
 * SinoScout™ V4.0 — Zero-cost Analytics Hook (Cloudflare Web Analytics + Microsoft Clarity)
 *
 * Replace the empty strings below once you activate your free accounts (both $0 forever):
 *   1. Cloudflare Web Analytics: https://dash.cloudflare.com/ -> Analytics & Logs -> Web Analytics
 *   2. Microsoft Clarity:        https://clarity.microsoft.com/ -> New Project -> Project ID
 *
 * Also tracks AI search referrals (chatgpt.com, perplexity.ai, claude.ai, gemini.google.com)
 * locally in console debug mode without collecting any PII or cookies.
 */
(function () {
  var CF_BEACON_TOKEN = ''; // e.g. 'abcdef1234567890...'
  var CLARITY_PROJECT_ID = ''; // e.g. 'abc123xyz'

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

  // Lightweight privacy-safe AI referrer event tagging (no cookies, no external ping if unconfigured)
  try {
    var ref = (document.referrer || '').toLowerCase();
    var aiHosts = ['chatgpt.com', 'perplexity.ai', 'claude.ai', 'gemini.google.com', 'copilot.microsoft.com', 'bing.com'];
    for (var i = 0; i < aiHosts.length; i++) {
      if (ref.indexOf(aiHosts[i]) !== -1) {
        window.__sinoscoutReferrer = aiHosts[i];
        break;
      }
    }
  } catch (e) {}
})();
