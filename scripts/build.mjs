#!/usr/bin/env node
/**
 * SinoScout™ V4.0 Static Site & Discovery Generator (zero external dependencies)
 * Reads data/categories.json + data/us-china-hts-2026.json and generates:
 *   - 30 upgraded existing pages (preserving exact slugs + Factory Verifier interactive scorer)
 *   - 6 new high-impact SEO/GEO pillar pages
 *   - embed/tariff-widget.html (standalone iframe widget with dofollow attribution)
 *   - privacy.html & terms.html (upgraded to V4.0 + static CSS + favicons + OG)
 *   - sitemap.xml, feed.xml, llms.txt, llms-full.txt
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

const SITE = 'https://www.nexuschinabiz.com';
const CREEM_AUDIT_49 = 'https://www.creem.io/product/prod_1tyRYQGhwdA6VrgZtfXJ8Q';
const CREEM_SOURCING_199 = 'https://www.creem.io/product/prod_7hPzBGiMJaNrqLYlIYyfh8';
const CREEM_STORE = 'https://creem.io/stores/sinoscout';
const SUPPORT_EMAIL = 'kevin@nexuschinabiz.com';
const FOUNDER_LINKEDIN = 'https://www.linkedin.com/in/kevin-zhang-nexuschinabiz/';
const OG_IMAGE = `${SITE}/og-cover.png`;
const UPDATED = '2026-12-29';
const RSS_DATE = 'Tue, 29 Dec 2026 06:40:00 GMT';
const VERSION = 'V4.0';

const catData = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/categories.json'), 'utf8'));
const dsData = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/us-china-hts-2026.json'), 'utf8'));
const pages = catData.pages;
const skus = dsData.items;
const pageBySlug = Object.fromEntries(pages.map(p => [p.slug, p]));

// SameAs entity graph for Organization schema (resolves collision with sinoscout.com!)
const ORG_SCHEMA = {
  '@type': 'Organization',
  '@id': `${SITE}/#organization`,
  name: 'SinoScout by Nexus China Biz',
  alternateName: ['SinoScout™', 'Nexus China Biz'],
  url: `${SITE}/`,
  logo: `${SITE}/logo-512.png`,
  email: SUPPORT_EMAIL,
  founder: {
    '@type': 'Person',
    name: 'Kevin Zhang',
    jobTitle: 'Founder & Lead Industrial Due Diligence Auditor',
    url: FOUNDER_LINKEDIN
  },
  sameAs: [
    FOUNDER_LINKEDIN,
    'https://github.com/smartimberwolf-coder',
    'https://github.com/smartimberwolf-coder/sinoscout',
    'https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset',
    'https://medium.com/@smartimberwolf',
    'https://nexuschinabiz.substack.com',
    'https://www.producthunt.com/products/sinoscout',
    'https://www.saashub.com/sinoscout-alternatives',
    CREEM_STORE
  ]
};

const esc = (s) => String(s ?? '')
  .replace(/&/g, '&amp;')
  .replace(/</g, '&lt;')
  .replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;');

const escAttr = (s) => esc(s);

function headHtml({ title, description, canonical, ldGraph, robots = 'index, follow' }) {
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>${esc(title)}</title>
  <meta name="description" content="${escAttr(description)}" />
  <meta name="robots" content="${robots}" />
  <link rel="canonical" href="${canonical}" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <meta property="og:site_name" content="SinoScout™ by Nexus China Biz" />
  <meta property="og:title" content="${escAttr(title)}" />
  <meta property="og:description" content="${escAttr(description)}" />
  <meta property="og:url" content="${canonical}" />
  <meta property="og:type" content="website" />
  <meta property="og:image" content="${OG_IMAGE}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${escAttr(title)}" />
  <meta name="twitter:description" content="${escAttr(description)}" />
  <meta name="twitter:image" content="${OG_IMAGE}" />
  <link rel="stylesheet" href="/assets/styles.css" />
  <link rel="alternate" type="application/rss+xml" title="SinoScout™ 2026 Tariff Updates" href="/feed.xml" />
  <script src="/assets/analytics.js" defer></script>
  ${ldGraph ? `<script type="application/ld+json">\n${JSON.stringify({ '@context': 'https://schema.org', '@graph': ldGraph }, null, 2)}\n  </script>` : ''}
</head>`;
}

function headerHtml() {
  return `<header class="sticky top-0 z-30 border-b border-slate-800 bg-slate-950/95 backdrop-blur">
    <div class="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between gap-3">
      <a href="/" class="flex items-center gap-2.5 shrink-0">
        <img src="/favicon.svg" alt="SinoScout" width="32" height="32" class="w-8 h-8 rounded-lg" />
        <div class="leading-tight">
          <div class="font-extrabold text-white text-sm tracking-tight">SinoScout™</div>
          <div class="text-[10px] text-teal-400 font-semibold">by Nexus China Biz · ${VERSION}</div>
        </div>
      </a>
      <nav class="hidden md:flex items-center gap-4 text-xs font-semibold text-slate-300">
        <a href="/2026-us-china-tariff-stacking-table" class="hover:text-teal-300 transition">60-SKU Table</a>
        <a href="/hts-9903-05-31-china-tariff-calculator" class="hover:text-teal-300 transition">9903.05.31 Guide</a>
        <a href="/section-232-9903-82-09-vs-9903-05-90-exemption" class="hover:text-teal-300 transition">Sec 232 Rules</a>
        <a href="/cbp-foreign-ior-ctpat-2027-checker" class="hover:text-teal-300 transition">Jan 5 IOR</a>
        <a href="/1688-factory-verification-guide" class="hover:text-teal-300 transition">Factory Verifier</a>
        <a href="/sample-dossier" class="hover:text-teal-300 transition">Sample Dossier</a>
      </nav>
      <a href="/#free-factory-check" class="px-3.5 py-1.5 rounded-lg bg-gradient-to-r from-emerald-500 to-teal-600 text-xs font-bold text-white shadow hover:opacity-95 transition shrink-0">Free 1688 Check →</a>
    </div>
  </header>`;
}

function footerHtml() {
  return `<footer class="border-t border-slate-800 bg-slate-950/90 mt-14">
    <div class="max-w-6xl mx-auto px-4 py-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-400">
      <div>© 2026–2027 SinoScout™ ${VERSION} (Operated by Nexus China Biz · nexuschinabiz.com) · Contact: <a href="mailto:${SUPPORT_EMAIL}" class="text-teal-400 hover:underline">${SUPPORT_EMAIL}</a></div>
      <div class="flex flex-wrap items-center justify-center gap-4">
        <a href="/" class="hover:text-white">Main Engine</a>
        <a href="/directory" class="hover:text-white">All Tools</a>
        <a href="/sample-dossier" class="hover:text-white">Sample</a>
        <a href="/data/us-china-hts-2026.csv" class="hover:text-white">CSV Data</a>
        <a href="/privacy" class="hover:text-white">Privacy</a>
        <a href="/terms" class="hover:text-white">Terms</a>
        <a href="/llms.txt" class="hover:text-white">llms.txt</a>
      </div>
    </div>
  </footer>`;
}

function ctaBlockHtml(htsLabel, beltText) {
  return `<section id="human-sourcing" class="bg-gradient-to-br from-slate-900 to-slate-900/70 border border-teal-500/40 rounded-2xl p-5 sm:p-6 flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
    <div class="space-y-1.5 max-w-2xl">
      <div class="text-[11px] font-bold uppercase tracking-wider text-teal-300">Human-Verified · Kevin Zhang · ${esc(beltText)}</div>
      <h2 class="text-lg sm:text-xl font-extrabold text-white">Verify a ${esc(htsLabel)} Supplier or Source 3 Direct Plants</h2>
      <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">Remote GSXT license checks &amp; direct Mandarin outreach in ${esc(beltText)} (no on-site travel fees). Start free with 1 link, or order a $49 single audit (24h) / $199 3-factory dossier (48–72h). <a href="${FOUNDER_LINKEDIN}" target="_blank" rel="noopener noreferrer" class="text-teal-400 hover:underline">Kevin Zhang</a> · <a href="mailto:${SUPPORT_EMAIL}" class="text-teal-400 hover:underline">${SUPPORT_EMAIL}</a></p>
    </div>
    <div class="flex flex-col gap-2 w-full md:w-64 shrink-0 text-xs">
      <a href="/#free-factory-check" class="px-4 py-2 rounded-xl bg-teal-500/15 hover:bg-teal-500/25 border border-teal-500/40 font-extrabold text-teal-300 text-center">Free 1-Link 1688 Check →</a>
      <div class="grid grid-cols-2 gap-2">
        <a href="${CREEM_AUDIT_49}" target="_blank" rel="noopener noreferrer" class="py-2 px-2 rounded-lg border border-slate-700 bg-slate-950 hover:border-teal-500/60 font-bold text-slate-200 text-center">$49 Audit →</a>
        <a href="${CREEM_SOURCING_199}" target="_blank" rel="noopener noreferrer" class="py-2 px-2 rounded-lg bg-gradient-to-r from-emerald-500 to-teal-600 hover:opacity-95 font-extrabold text-white text-center shadow">$199 3-Plant →</a>
      </div>
      <div class="flex items-center justify-between text-[11px] text-slate-400 pt-1">
        <a href="/sample-dossier" class="text-teal-300 hover:underline">Sample Dossier</a>
        <a href="mailto:${SUPPORT_EMAIL}?subject=On-Site%20Factory%20Visit%20Quote" class="hover:text-white">On-Site $499+ ↗</a>
      </div>
    </div>
  </section>`;
}

function cheatSheetModalHtml() {
  return `<div class="bg-slate-900/70 border border-slate-800 rounded-xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
    <div class="text-xs text-slate-300"><strong class="text-white">Free 2026 Quick-Ref:</strong> Download our printable 1-page <span class="text-teal-300">9903.05.31 + Sec 232 + 1688 Vetting Cheat Sheet</span> or grab the raw 60-SKU CSV dataset.</div>
    <div class="flex flex-wrap gap-2 shrink-0">
      <button type="button" id="printCheatBtn" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-600 text-xs font-semibold text-white">Save 1-Page Sheet</button>
      <a href="/data/us-china-hts-2026.csv" download class="px-3 py-1.5 rounded-lg bg-teal-500/15 hover:bg-teal-500/25 border border-teal-500/40 text-xs font-semibold text-teal-300">Download 60-SKU CSV</a>
    </div>
  </div>`;
}

function relatedLinksHtml(slugs) {
  const valid = slugs.map(s => pageBySlug[s] || specialMeta[s]).filter(Boolean).slice(0, 6);
  const cards = valid.map(item => `
    <a href="/${item.slug}" class="block rounded-xl border border-slate-800 bg-slate-900/70 hover:border-teal-500/50 p-3.5 transition">
      <div class="text-[10px] font-bold text-teal-400 uppercase tracking-wide">${esc(item.hts ? `HTS ${item.hts}` : item.category)}</div>
      <div class="text-xs font-bold text-white mt-1 leading-snug">${esc(item.productName || item.label)}</div>
      <div class="text-[11px] text-slate-400 mt-1">${item.activeTotalPct !== undefined ? `Dec 2026 Duty: ${item.activeTotalPct}%` : esc(item.sub || 'Interactive Guide')}</div>
    </a>`).join('');
  return `<section class="space-y-3">
    <div class="flex items-center justify-between gap-2">
      <h2 class="text-sm sm:text-base font-bold text-white">Related 2026 Tools &amp; HTS Guides</h2>
      <a href="/directory" class="text-xs text-teal-400 hover:underline">Browse Full Directory →</a>
    </div>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">${cards}</div>
  </section>`;
}

const specialMeta = {
  '2026-us-china-tariff-stacking-table': { slug: '2026-us-china-tariff-stacking-table', category: 'Dataset', label: '60-SKU 2026 Tariff Stacking Table', sub: 'Searchable CSV/JSON Database' },
  'hts-9903-05-31-china-tariff-calculator': { slug: 'hts-9903-05-31-china-tariff-calculator', category: 'Legal Guide', label: '9903.05.31 (+12.5%) Calculator', sub: 'Note 52 Exemptions & CSMS 69326983' },
  '1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage': { slug: '1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage', category: 'Arbitrage', label: 'Coffee Grinder 8509 vs 8210 (24.5% Gap)', sub: '16.7% Electric vs 41.2% Manual' },
  'section-232-9903-82-09-vs-9903-05-90-exemption': { slug: 'section-232-9903-82-09-vs-9903-05-90-exemption', category: 'Sec 232', label: 'Sec 232 9903.82.09 vs 9903.05.90', sub: 'Prevent 12.5% Double-Stacking' },
  'cbp-foreign-ior-ctpat-2027-checker': { slug: 'cbp-foreign-ior-ctpat-2027-checker', category: 'Jan 5 2027 Rule', label: 'CBP Foreign IOR & CTPAT Checker', sub: '19 CFR Part 110 · CSMS 70652318' },
  'sample-dossier': { slug: 'sample-dossier', category: 'Preview', label: 'Redacted Direct Factory Dossier Sample', sub: 'See Exact $49 / $199 Deliverables' },
  'directory': { slug: 'directory', category: 'Hub', label: 'Full Tool & Category Directory', sub: 'All Calculators & Datasets' }
};

function verifierWidgetHtml() {
  return `<section id="verifier-tool" class="bg-slate-900 border-2 border-teal-500/50 rounded-2xl p-5 sm:p-6 shadow-xl space-y-5">
    <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
      <div>
        <span class="text-[11px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">Interactive Scorer · Zero Login</span>
        <h2 class="text-lg sm:text-xl font-extrabold text-white mt-1">Instant 1688 Supplier Authenticity Scorer (0–100 Pts)</h2>
      </div>
      <span id="liveVerBadge" class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">Tier-1 Verified Direct Factory</span>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-12 gap-5">
      <div class="md:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
        <div>
          <label for="vBadge" class="block font-semibold text-slate-300 mb-1">1. 1688 Store Badge Tier</label>
          <select id="vBadge" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="30">Super Factory (超级工厂 — TUV/SGS Audited)</option>
            <option value="24" selected>Bull Head (牛头实力商家 — Verified Plant)</option>
            <option value="10">Basic Chengxintong (普通诚信通 ¥6,688)</option>
            <option value="0">Unverified / &lt; 1 Year Store</option>
          </select>
        </div>
        <div>
          <label for="vLic" class="block font-semibold text-slate-300 mb-1">2. Business License Scope (经营范围)</label>
          <select id="vLic" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="25" selected>Has 生产 / 制造 / 加工 (Manufacturing)</option>
            <option value="6">Only 批发 / 销售 / 贸易 (Trading Middleman)</option>
            <option value="0">Hidden / Unclear License</option>
          </select>
        </div>
        <div>
          <label for="vRep" class="block font-semibold text-slate-300 mb-1">3. 30-Day Repurchase Rate (回头率)</label>
          <select id="vRep" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="15" selected>High B2B Retention: ≥ 28%</option>
            <option value="10">Moderate: 15% – 27%</option>
            <option value="2">Low: &lt; 15% (Retail Reseller Signal)</option>
          </select>
        </div>
        <div>
          <label for="vBelt" class="block font-semibold text-slate-300 mb-1">4. Industrial Belt Match (源头产业带)</label>
          <select id="vBelt" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="15" selected>Exact Cluster (e.g. Ningbo Plastics, Shenzhen 3C)</option>
            <option value="7">Same Province, Commercial Office</option>
            <option value="0">Inland Residential Mismatch</option>
          </select>
        </div>
        <div>
          <label for="vSku" class="block font-semibold text-slate-300 mb-1">5. SKU Catalog Focus</label>
          <select id="vSku" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="10" selected>1–2 Core Mold Lines (True Plant)</option>
            <option value="2">500+ Random Unrelated Gadgets</option>
          </select>
        </div>
        <div>
          <label for="vArea" class="block font-semibold text-slate-300 mb-1">6. Verified Plant Area (厂房面积)</label>
          <select id="vArea" class="v-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
            <option value="11" selected>&gt; 2,000 m² Audited Workshop</option>
            <option value="5">500 – 2,000 m² Small Workshop</option>
            <option value="0">Not Listed / &lt; 200 m² Office</option>
          </select>
        </div>
      </div>
      <div class="md:col-span-5 bg-slate-950 border border-slate-800 rounded-xl p-4 flex flex-col justify-between gap-3">
        <div class="flex items-center gap-4">
          <div class="w-20 h-20 rounded-2xl bg-emerald-500/15 border-2 border-emerald-400 flex flex-col items-center justify-center shrink-0">
            <span id="liveVerPts" class="text-3xl font-extrabold text-emerald-400">95</span>
            <span class="text-[10px] text-slate-400 font-bold">/ 100 PTS</span>
          </div>
          <div class="text-xs space-y-1">
            <div id="liveVerTitle" class="font-bold text-sm text-white">True Source Manufacturer (真源头工厂)</div>
            <p id="liveVerMsg" class="text-slate-300 leading-relaxed">Holds manufacturing license inside primary cluster. Safe for OEM customization &amp; tier-1 EXW negotiation.</p>
          </div>
        </div>
        <div class="space-y-1.5 pt-2 border-t border-slate-800">
          <div class="flex items-center justify-between text-[11px]">
            <span class="text-slate-400 font-semibold">Native Chinese 1688 Inquiry Script:</span>
            <button type="button" id="copyVerScriptBtn" class="text-teal-300 hover:underline font-bold">Copy Chinese Script</button>
          </div>
          <textarea id="verScriptOut" rows="3" readonly class="w-full bg-slate-900 border border-slate-800 rounded-lg p-2 text-[11px] text-amber-200 font-mono">王总您好，我们是北美亚马逊与TikTok跨境采购团队，看中贵厂产品，想先拿3个样品测款，达标后首单200件起按月返单，请发EXW不含税梯度报价单及外箱体积重量，谢谢！</textarea>
        </div>
      </div>
    </div>
  </section>`;
}

function renderCategoryPage(p) {
  const canonical = p.url;
  const ldGraph = [
    ORG_SCHEMA,
    {
      '@type': 'WebApplication',
      '@id': `${canonical}#app`,
      name: p.h1,
      url: canonical,
      applicationCategory: 'BusinessApplication',
      operatingSystem: 'All',
      dateModified: UPDATED,
      publisher: { '@id': `${SITE}/#organization` },
      ...(p.slug === '1688-pet-products-dog-collar-hts-4201-tariff-calculator' ? {
        sameAs: [
          'https://medium.com/@smartimberwolf/dog-collar-hs-code-4201-00-30-7f34f4be337a',
          'https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset/blob/main/docs/dog-collar-hts-4201-00-30-tariff-and-1688-sourcing.md'
        ]
      } : {}),
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD', description: 'Free interactive Dec 2026 US-China HTS tariff & 1688 landed cost calculator' }
    },
    {
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'SinoScout™', item: `${SITE}/` },
        { '@type': 'ListItem', position: 2, name: p.category, item: `${SITE}/directory` },
        { '@type': 'ListItem', position: 3, name: p.productName, item: canonical }
      ]
    },
    {
      '@type': 'FAQPage',
      mainEntity: p.faqs.map(([q, a]) => ({
        '@type': 'Question',
        name: q,
        acceptedAnswer: { '@type': 'Answer', text: a }
      }))
    }
  ];

  const exwUsd = (p.rmb / catData.fxDefault).toFixed(2);
  const dutyActiveUsd = ((p.rmb / catData.fxDefault) * (p.activeTotalPct / 100)).toFixed(2);
  const dutyLegacyUsd = ((p.rmb / catData.fxDefault) * (p.legacyTotalPct / 100)).toFixed(2);
  const dutyDeltaUsd = (parseFloat(dutyActiveUsd) - parseFloat(dutyLegacyUsd)).toFixed(2);
  const freightUsd = (p.wt * p.ship + 0.57).toFixed(2);
  const landedUsd = (parseFloat(exwUsd) + parseFloat(dutyActiveUsd) + parseFloat(freightUsd)).toFixed(2);
  const chFee = (p.retail * 0.08 + 4.25).toFixed(2);
  const netUsd = (p.retail - parseFloat(landedUsd) - parseFloat(chFee)).toFixed(2);
  const marginPct = p.retail > 0 ? ((parseFloat(netUsd) / p.retail) * 100).toFixed(1) : '0.0';
  const batchProfit = Math.round(parseFloat(netUsd) * 200);

  const arbRowsHtml = p.tariffArbitrage.rows.map(r => `
    <tr class="border-t border-slate-800">
      <td class="py-2.5 pr-3 text-slate-200 font-medium">${esc(r[0])}</td>
      <td class="py-2.5 px-2 font-mono text-teal-300">${esc(r[1])}</td>
      <td class="py-2.5 px-2 text-slate-400">${esc(r[2])}</td>
      <td class="py-2.5 pl-2 text-right font-bold ${String(r[3]).includes('Overpaid') || parseFloat(r[3]) >= 35 ? 'text-rose-300' : 'text-emerald-300'}">${esc(r[3])}</td>
    </tr>`).join('');

  const complianceHtml = p.complianceChecklist.map(c => `<li class="flex items-start gap-2.5"><span class="text-teal-400 font-bold mt-0.5">✓</span><span>${esc(c)}</span></li>`).join('');
  const trapsHtml = p.factoryVettingTraps.map(t => `<li class="flex items-start gap-2.5"><span class="text-amber-400 font-bold mt-0.5">!</span><span>${esc(t)}</span></li>`).join('');
  const faqsHtml = p.faqs.map(([q, a]) => `
    <details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4">
      <summary class="font-bold text-sm text-white cursor-pointer list-none flex items-center justify-between gap-2">
        <span>${esc(q)}</span><span class="text-teal-400 text-xs shrink-0">+</span>
      </summary>
      <p class="text-xs sm:text-sm text-slate-300 leading-relaxed mt-2.5">${esc(a)}</p>
    </details>`).join('');

  const hasExtraStress = typeof p.stressTestExtraPct === 'number' && p.stressTestExtraPct !== 0;

  return `${headHtml({ title: p.shortTitle, description: p.metaDescription, canonical, ldGraph })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <nav class="text-[11px] text-slate-400 flex flex-wrap items-center gap-1.5" aria-label="Breadcrumb">
      <a href="/" class="hover:text-teal-300">SinoScout™</a><span>/</span>
      <a href="/directory" class="hover:text-teal-300">${esc(p.category)}</a><span>/</span>
      <span class="text-slate-200">${esc(p.productName)}</span>
    </nav>

    <section class="space-y-3">
      <div class="flex flex-wrap items-center gap-2 text-[11px] font-bold">
        <span class="px-2.5 py-0.5 rounded-full bg-teal-500/15 text-teal-300 border border-teal-500/30">HTS ${esc(p.hts)}</span>
        <span class="px-2.5 py-0.5 rounded-full ${p.activeTotalPct >= 30 ? 'bg-rose-500/15 text-rose-300 border border-rose-500/30' : 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'}">Dec 2026 Duty: ${p.activeTotalPct}%</span>
        <span class="px-2.5 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-700">Verified ${UPDATED}</span>
      </div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight leading-tight">${esc(p.h1)}</h1>
      <div class="bg-slate-900/95 border-l-4 border-teal-400 rounded-r-xl p-4 sm:p-5">
        <div class="text-[11px] uppercase tracking-wider font-bold text-teal-400 mb-1">2026 Quick Answer (USITC Rev 24 · CSMS 69326983)</div>
        <p class="text-sm text-slate-200 leading-relaxed">${esc(p.answerFirstSummary)}</p>
        <div class="mt-2 text-[11px] text-slate-400">Primary legal basis: <a href="https://hts.usitc.gov/search?query=${encodeURIComponent(p.hts.slice(0, 7))}" target="_blank" rel="noopener noreferrer" class="text-teal-400 hover:underline">USITC HTS Search ↗</a> · <a href="https://www.whitehouse.gov/wp-content/uploads/2026/07/ANNEX.pdf" target="_blank" rel="noopener noreferrer" class="text-teal-400 hover:underline">Note 52 Annex ↗</a></div>
      </div>
    </section>

    ${p.kind === 'verifier' ? verifierWidgetHtml() : ''}

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-5 shadow-xl">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
        <div>
          <h2 class="text-lg font-extrabold text-white">${esc(p.productName)} — Dual-Scenario Landed Cost Model</h2>
          <p class="text-xs text-slate-400 mt-0.5">Default FX: <strong class="text-slate-200">1 USD = ${catData.fxDefault} CNY</strong> · Toggle pre- vs. post-July-24-2026 tariff regimes below.</p>
        </div>
        <div class="flex flex-wrap items-center gap-2 text-xs">
          <button type="button" id="modeActiveBtn" class="px-3 py-1.5 rounded-lg bg-teal-500/20 text-teal-300 border border-teal-500/50 font-bold">Dec 2026 Active (${p.activeTotalPct}%)</button>
          <button type="button" id="modeLegacyBtn" class="px-3 py-1.5 rounded-lg bg-slate-950 text-slate-400 border border-slate-700 font-semibold">Pre-July 24 (${p.legacyTotalPct}%)</button>
          ${hasExtraStress ? `<button type="button" id="modeStressBtn" class="px-3 py-1.5 rounded-lg bg-amber-500/10 text-amber-300 border border-amber-500/40 font-semibold">${esc(p.stressTestLabel)}</button>` : ''}
        </div>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-5 gap-3 text-xs">
        <div>
          <label for="qRmb" class="block font-semibold text-slate-300 mb-1">EXW (¥ RMB)</label>
          <input id="qRmb" type="number" step="0.5" value="${p.rmb}" class="q-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div>
          <label for="qWeight" class="block font-semibold text-slate-300 mb-1">Weight (kg)</label>
          <input id="qWeight" type="number" step="0.05" value="${p.wt}" class="q-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div>
          <label for="qDuty" class="block font-semibold text-slate-300 mb-1">US Duty (%)</label>
          <input id="qDuty" type="number" step="0.1" value="${p.activeTotalPct}" class="q-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div>
          <label for="qShip" class="block font-semibold text-slate-300 mb-1">DDP Freight</label>
          <select id="qShip" class="q-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2 py-2 text-white font-semibold">
            <option value="2.2"${p.ship === 2.2 ? ' selected' : ''}>Matson Sea ($2.2/kg)</option>
            <option value="5.8"${p.ship === 5.8 ? ' selected' : ''}>Air DDP ($5.8/kg)</option>
            <option value="9.5">Express ($9.5/kg)</option>
          </select>
        </div>
        <div class="col-span-2 sm:col-span-1">
          <label for="qRetail" class="block font-semibold text-slate-300 mb-1">US Retail ($)</label>
          <input id="qRetail" type="number" step="0.5" value="${p.retail}" class="q-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
      </div>

      <label class="inline-flex items-center gap-2 text-xs text-slate-300 cursor-pointer">
        <input id="qMpf" type="checkbox" class="q-in rounded border-slate-600 bg-slate-950" />
        <span>Include formal entry customs fees: <strong>MPF 0.3464%</strong> + Ocean HMF 0.125% (~0.47% on sea / 0.35% on air)</span>
      </label>

      <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 pt-1">
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5">
          <div class="text-[11px] text-slate-400">1688 EXW (USD)</div>
          <div id="outExw" class="text-xl font-extrabold text-white mt-0.5">$${exwUsd}</div>
          <div class="text-[11px] text-slate-400 mt-0.5">vs. $${p.ali.toFixed(2)} reseller</div>
        </div>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5">
          <div class="text-[11px] text-slate-400">US Customs Duty</div>
          <div id="outDuty" class="text-xl font-extrabold text-amber-300 mt-0.5">$${dutyActiveUsd}</div>
          <div id="outDelta" class="text-[11px] text-slate-400 mt-0.5">vs. Pre-Jul 24: ${parseFloat(dutyDeltaUsd) >= 0 ? '+' : ''}$${dutyDeltaUsd}/unit</div>
        </div>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5">
          <div class="text-[11px] text-slate-400">Doorstep Landed Cost</div>
          <div id="outLanded" class="text-xl font-extrabold text-teal-300 mt-0.5">$${landedUsd}</div>
          <div id="outFreight" class="text-[11px] text-slate-400 mt-0.5">Incl. $${freightUsd} DDP + 3PL</div>
        </div>
        <div class="bg-slate-950 border border-emerald-500/30 rounded-xl p-3.5">
          <div class="text-[11px] text-slate-400">Est. Net Profit / Unit</div>
          <div id="outProfit" class="text-xl font-extrabold text-emerald-400 mt-0.5">$${netUsd} <span class="text-xs font-semibold">(${marginPct}%)</span></div>
          <div id="outBatch" class="text-[11px] text-emerald-300/80 mt-0.5">200-Unit Profit: $${batchProfit.toLocaleString()}</div>
        </div>
      </div>

      <div class="overflow-x-auto pt-2">
        <table class="w-full text-xs text-left border-collapse">
          <thead>
            <tr class="text-slate-400 border-b border-slate-800">
              <th class="py-2 pr-3">Tariff Layer</th>
              <th class="py-2 px-2">HTS / Ch. 99 Heading</th>
              <th class="py-2 px-2">Applied Rate</th>
              <th class="py-2 pl-2 text-right">Notes</th>
            </tr>
          </thead>
          <tbody>
            <tr class="border-t border-slate-800/70">
              <td class="py-2 pr-3 text-slate-200 font-medium">Column 1 MFN Base</td>
              <td class="py-2 px-2 font-mono text-teal-300">${esc(p.hts)}</td>
              <td class="py-2 px-2 font-bold text-white">${p.mfnBasePct.toFixed(1)}%</td>
              <td class="py-2 pl-2 text-right text-slate-400">${esc(p.htsLabel.slice(0, 48))}</td>
            </tr>
            <tr class="border-t border-slate-800/70">
              <td class="py-2 pr-3 text-slate-200 font-medium">Section 301 (2018 Lists)</td>
              <td class="py-2 px-2 font-mono text-teal-300">${esc(p.sec301ListCode)}</td>
              <td class="py-2 px-2 font-bold text-white">${p.sec301ListPct.toFixed(1)}%</td>
              <td class="py-2 pl-2 text-right text-slate-400">Additive on customs value</td>
            </tr>
            <tr class="border-t border-slate-800/70">
              <td class="py-2 pr-3 text-slate-200 font-medium">Section 301 Forced Labor</td>
              <td class="py-2 px-2 font-mono ${p.forcedLaborPct === 0 ? 'text-emerald-300' : 'text-amber-300'}">${esc(p.forcedLaborCode)}</td>
              <td class="py-2 px-2 font-bold text-white">${p.forcedLaborPct.toFixed(1)}%</td>
              <td class="py-2 pl-2 text-right text-slate-400">Eff. July 24, 2026 (Note 52)</td>
            </tr>
            ${p.sec232Pct > 0 ? `<tr class="border-t border-slate-800/70">
              <td class="py-2 pr-3 text-slate-200 font-medium">Section 232 Metals Annex I-B</td>
              <td class="py-2 px-2 font-mono text-rose-300">${esc(p.sec232Code)}</td>
              <td class="py-2 px-2 font-bold text-rose-300">${p.sec232Pct.toFixed(1)}%</td>
              <td class="py-2 pl-2 text-right text-slate-400">Full value; triggers 9903.05.90</td>
            </tr>` : ''}
            <tr class="border-t-2 border-teal-500/40 bg-slate-950/60">
              <td class="py-2.5 pr-3 font-extrabold text-white">Total Active US Duty (CN Origin)</td>
              <td class="py-2.5 px-2 font-mono text-teal-300">Additive Stack</td>
              <td class="py-2.5 px-2 font-extrabold text-teal-300">${p.activeTotalPct.toFixed(1)}%</td>
              <td class="py-2.5 pl-2 text-right text-slate-400">Excl. MPF/HMF (~0.47%)</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="text-[11px] text-slate-400 leading-relaxed">${esc(p.forcedLaborNote)}</p>
    </section>

    <section class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-3">
      <h2 class="text-base sm:text-lg font-extrabold text-white">${esc(p.tariffArbitrage.headline)}</h2>
      <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">${esc(p.tariffArbitrage.body)}</p>
      <div class="overflow-x-auto">
        <table class="w-full text-xs text-left border-collapse mt-2">
          <thead>
            <tr class="text-slate-400 border-b border-slate-800">
              <th class="py-2 pr-3">Product Variant</th>
              <th class="py-2 px-2">HTS Code</th>
              <th class="py-2 px-2">Duty Stack</th>
              <th class="py-2 pl-2 text-right">Dec 2026 Total</th>
            </tr>
          </thead>
          <tbody>${arbRowsHtml}</tbody>
        </table>
      </div>
    </section>

    <section class="grid grid-cols-1 md:grid-cols-2 gap-5">
      <div class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 space-y-3">
        <h2 class="text-base font-extrabold text-white">US Compliance &amp; Customs Checklist</h2>
        <ul class="space-y-2.5 text-xs sm:text-sm text-slate-300 leading-relaxed">${complianceHtml}</ul>
      </div>
      <div class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 space-y-3">
        <h2 class="text-base font-extrabold text-white">1688 Belt Vetting &amp; Middleman Traps</h2>
        <p class="text-xs text-teal-300 font-semibold">${esc(p.belt)}</p>
        <ul class="space-y-2.5 text-xs sm:text-sm text-slate-300 leading-relaxed">${trapsHtml}</ul>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3 mt-2 space-y-2">
          <div class="text-[11px] text-slate-400 font-semibold">Native 1688 Factory Keyword:</div>
          <div id="kwText" class="font-mono text-xs text-amber-200 break-all">${esc(p.kw)}</div>
          <div class="flex flex-wrap gap-2">
            <button type="button" id="copyKwPageBtn" class="px-3 py-1.5 rounded-lg bg-teal-600/25 hover:bg-teal-600/40 border border-teal-500/40 text-xs font-bold text-teal-200">Copy Chinese Keyword</button>
            <a href="https://s.1688.com/selloffer/offer_search.htm?keywords=${encodeURIComponent(p.kw)}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-white">Open 1688.com ↗</a>
          </div>
        </div>
      </div>
    </section>

    ${cheatSheetModalHtml()}
    ${ctaBlockHtml(`HTS ${p.hts}`, p.belt.split(' (')[0])}

    <section id="faq" class="space-y-3">
      <h2 class="text-lg font-extrabold text-white">Frequently Asked Questions (${esc(p.productName)})</h2>
      <div class="space-y-2.5">${faqsHtml}</div>
    </section>

    ${relatedLinksHtml(p.relatedSlugs)}

    <p class="text-[11px] text-slate-500 leading-relaxed">Disclaimer: Duty rates reflect published USITC Harmonized Tariff Schedule Rev 24, 9903.05.31 (effective July 24, 2026), and Section 232 Annex I-B (9903.82.09) for supply-chain budgeting. Final classification rests with CBP and your licensed customs broker. De Minimis Section 321 ended globally August 29, 2025; CBP foreign IOR CTPAT rules take effect January 5, 2027.</p>
  </main>
  ${footerHtml()}
  <script>
    (function () {
      var fx = ${catData.fxDefault};
      var activeDuty = ${p.activeTotalPct};
      var legacyDuty = ${p.legacyTotalPct};
      var stressDuty = ${hasExtraStress ? (p.activeTotalPct + p.stressTestExtraPct).toFixed(2) : p.activeTotalPct};
      var qDuty = document.getElementById('qDuty');
      function setActiveBtn(id) {
        ['modeActiveBtn', 'modeLegacyBtn', 'modeStressBtn'].forEach(function (bid) {
          var el = document.getElementById(bid);
          if (!el) return;
          if (bid === id) {
            el.className = 'px-3 py-1.5 rounded-lg bg-teal-500/20 text-teal-300 border border-teal-500/50 font-bold';
          } else {
            el.className = 'px-3 py-1.5 rounded-lg bg-slate-950 text-slate-400 border border-slate-700 font-semibold';
          }
        });
      }
      function recalc() {
        var rmb = parseFloat(document.getElementById('qRmb').value) || 0;
        var wt = parseFloat(document.getElementById('qWeight').value) || 0;
        var dutyPct = parseFloat(qDuty.value) || 0;
        var shipRate = parseFloat(document.getElementById('qShip').value) || 2.20;
        var retail = parseFloat(document.getElementById('qRetail').value) || 0;
        var useMpf = document.getElementById('qMpf').checked;
        var exwUsd = rmb / fx;
        var mpfPct = useMpf ? (shipRate <= 2.5 ? 0.4714 : 0.3464) : 0;
        var dutyUsd = exwUsd * ((dutyPct + mpfPct) / 100);
        var legacyUsd = exwUsd * (legacyDuty / 100);
        var delta = dutyUsd - legacyUsd;
        var freightUsd = (wt * shipRate) + 0.57;
        var landed = exwUsd + dutyUsd + freightUsd;
        var chFee = (retail * 0.08) + 4.25;
        var net = retail - landed - chFee;
        var margin = retail > 0 ? (net / retail) * 100 : 0;
        document.getElementById('outExw').textContent = '$' + exwUsd.toFixed(2);
        document.getElementById('outDuty').textContent = '$' + dutyUsd.toFixed(2);
        document.getElementById('outDelta').textContent = 'vs. Pre-Jul 24: ' + (delta >= 0 ? '+$' : '-$') + Math.abs(delta).toFixed(2) + '/unit';
        document.getElementById('outFreight').textContent = 'Incl. $' + freightUsd.toFixed(2) + ' DDP + 3PL';
        document.getElementById('outLanded').textContent = '$' + landed.toFixed(2);
        document.getElementById('outProfit').innerHTML = (net >= 0 ? '$' : '-$') + Math.abs(net).toFixed(2) + ' <span class="text-xs font-semibold">(' + margin.toFixed(1) + '%)</span>';
        document.getElementById('outBatch').textContent = '200-Unit Profit: ' + (net >= 0 ? '$' : '-$') + Math.abs(Math.round(net * 200)).toLocaleString();
      }
      var mbA = document.getElementById('modeActiveBtn');
      var mbL = document.getElementById('modeLegacyBtn');
      var mbS = document.getElementById('modeStressBtn');
      if (mbA) mbA.addEventListener('click', function () { qDuty.value = activeDuty; setActiveBtn('modeActiveBtn'); recalc(); });
      if (mbL) mbL.addEventListener('click', function () { qDuty.value = legacyDuty; setActiveBtn('modeLegacyBtn'); recalc(); });
      if (mbS) mbS.addEventListener('click', function () { qDuty.value = stressDuty; setActiveBtn('modeStressBtn'); recalc(); });
      document.querySelectorAll('.q-in').forEach(function (el) {
        el.addEventListener('input', recalc);
        el.addEventListener('change', recalc);
      });
      var copyBtn = document.getElementById('copyKwPageBtn');
      if (copyBtn) {
        copyBtn.addEventListener('click', function () {
          var kw = document.getElementById('kwText').textContent;
          if (navigator.clipboard) navigator.clipboard.writeText(kw);
          copyBtn.textContent = 'Copied ✓';
          setTimeout(function () { copyBtn.textContent = 'Copy Chinese Keyword'; }, 1800);
        });
      }
      var printBtn = document.getElementById('printCheatBtn');
      if (printBtn) {
        printBtn.addEventListener('click', function () { window.print(); });
      }
      var vIns = document.querySelectorAll('.v-in');
      if (vIns.length > 0) {
        function recalcVer() {
          var pts = 0;
          for (var j = 0; j < vIns.length; j++) pts += parseInt(vIns[j].value, 10) || 0;
          pts = Math.min(100, pts);
          document.getElementById('liveVerPts').textContent = pts;
          var badge = document.getElementById('liveVerBadge');
          var title = document.getElementById('liveVerTitle');
          var msg = document.getElementById('liveVerMsg');
          if (pts >= 80) {
            badge.textContent = 'Tier-1 Verified Direct Factory';
            badge.className = 'px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40';
            title.textContent = 'True Source Manufacturer (真源头工厂)';
            msg.textContent = 'Holds manufacturing license inside primary cluster. Safe for private-label & tier-1 EXW negotiation.';
          } else if (pts >= 55) {
            badge.textContent = 'Tier-2 Hybrid Workshop / Wholesaler';
            badge.className = 'px-3 py-1 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40';
            title.textContent = 'Hybrid Assembler or Authorized Distributor';
            msg.textContent = 'Acceptable for 50–100 unit spot tests, but request live workshop video before bulk tooling.';
          } else {
            badge.textContent = 'High Risk: Trading Middleman';
            badge.className = 'px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40';
            title.textContent = 'Trading Company Reseller Alert (二道贩子)';
            msg.textContent = 'Profile matches a trading middleman adding 25%–45% markup. Filter by 生产/加工 in primary industrial belt.';
          }
        }
        vIns.forEach(function (el) { el.addEventListener('change', recalcVer); });
        var cpSc = document.getElementById('copyVerScriptBtn');
        if (cpSc) {
          cpSc.addEventListener('click', function () {
            var sc = document.getElementById('verScriptOut').value;
            if (navigator.clipboard) navigator.clipboard.writeText(sc);
            cpSc.textContent = 'Copied ✓';
            setTimeout(function () { cpSc.textContent = 'Copy Chinese Script'; }, 1800);
          });
        }
      }
      recalc();
    })();
  </script>
</body>
</html>
`;
}

// ---------------------------------------------------------------------------
// 6 NEW PILLAR PAGES + EMBED WIDGET
// ---------------------------------------------------------------------------

function buildStackingTablePage() {
  const slug = '2026-us-china-tariff-stacking-table';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ['How many SKUs are included in the SinoScout 2026 Tariff Table?', '60 high-demand Amazon FBA, TikTok Shop US, and Shopify products imported from China, each mapped to exact HTS codes, Column 1 MFN rates, 2018 Section 301 Lists, heading 9903.05.31 (+12.5%), 9903.05.86/9903.05.90 exemptions, and Section 232 (9903.82.09).'],
    ['Are the CSV and JSON files free to download and reuse?', 'Yes. Both files are released under the MIT license with zero login required. Attribute SinoScout by Nexus China Biz (nexuschinabiz.com) when embedding or republishing.'],
    ['Why do stainless steel tumblers show 27.0% instead of 39.5%?', 'Under U.S. Note 52(f) heading 9903.05.90, derivative metal articles covered by Section 232 Annex I-B (9903.82.09 at 25%) are exempt from the July 24, 2026 +12.5% forced-labor tariff (9903.05.31).'],
    ['Can I embed the free 2026 China tariff calculator on my own blog?', 'Yes. Copy the one-line iframe snippet below to add our responsive calculator widget free to any sourcing blog, freight forwarder page, or Shopify guide.']
  ];
  const ldGraph = [
    ORG_SCHEMA,
    {
      '@type': 'Dataset',
      name: '2026 US-China Import Tariff Stacking Dataset (60 E-Commerce SKUs)',
      description: 'Open MIT dataset mapping 60 Amazon/TikTok import SKUs to USITC HTS Rev 24, Section 301 Lists, 9903.05.31 (+12.5%), 9903.05.86/9903.05.90 exemptions, and Section 232 (9903.82.09).',
      url: canonical,
      license: 'https://opensource.org/licenses/MIT',
      dateModified: UPDATED,
      creator: { '@id': `${SITE}/#organization` },
      distribution: [
        { '@type': 'DataDownload', encodingFormat: 'text/csv', contentUrl: `${SITE}/data/us-china-hts-2026.csv` },
        { '@type': 'DataDownload', encodingFormat: 'application/json', contentUrl: `${SITE}/data/us-china-hts-2026.json` }
      ]
    },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  const embedCode = `<iframe src="${SITE}/embed/tariff-widget" width="100%" height="520" style="border:1px solid #1e293b;border-radius:12px;" loading="lazy" title="SinoScout 2026 US-China Tariff Calculator"></iframe>`;
  const rowsJson = JSON.stringify(skus);
  const categories = [...new Set(skus.map(s => s.category))];
  const catOpts = categories.map(c => `<option value="${escAttr(c)}">${esc(c)}</option>`).join('');

  return `${headHtml({
    title: '2027 US-China Tariff Table: 60 SKUs + Free CSV/JSON',
    description: 'Searchable 2027 US-China tariff stacking table for 60 Amazon/TikTok SKUs: MFN, Sec 301, 9903.05.31 (+12.5%), 9903.05.86/.90 exemptions & Sec 232 CSV.',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-6xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-3">
      <div class="text-xs font-bold text-teal-400 uppercase tracking-wider">Open MIT Dataset · Updated ${UPDATED}</div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">2026 US-China Tariff Stacking Table (60 Verified E-Commerce SKUs)</h1>
      <p class="text-sm text-slate-300 max-w-3xl leading-relaxed">Search exact December 2026 landed duty rates across 60 high-margin Amazon FBA, TikTok Shop US, and Shopify SKUs—comparing <strong class="text-white">Pre-July-24 baseline</strong> versus <strong class="text-teal-300">Active Post-July-24 Law</strong> (including 9903.05.31 +12.5%, 9903.05.86 tech exemptions, and Section 232 9903.82.09 / 9903.05.90 carve-outs).</p>
      <div class="flex flex-wrap gap-2.5 pt-1">
        <a href="/data/us-china-hts-2026.csv" download class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-bold text-white">Download CSV (60 SKUs)</a>
        <a href="/data/us-china-hts-2026.json" download class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 border border-slate-600 text-xs font-bold text-white">Download JSON API</a>
        <a href="https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset" target="_blank" rel="noopener noreferrer" class="px-4 py-2 rounded-xl border border-teal-500/40 text-xs font-bold text-teal-300 hover:bg-teal-500/10">Open GitHub Dataset ↗</a>
      </div>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-4 sm:p-5 space-y-4">
      <div class="flex flex-col sm:flex-row gap-3">
        <input id="tblSearch" type="search" placeholder="Search product, HTS (e.g. 8517, 7323, coffee, sunglasses, 9903.05.86)..." class="flex-1 bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-xs sm:text-sm text-white" />
        <select id="tblCat" class="bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-xs text-white">
          <option value="">All Categories (60)</option>
          ${catOpts}
        </select>
        <select id="tblFilter" class="bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-xs text-white">
          <option value="">All Regimes</option>
          <option value="exempt86">9903.05.86 Exempt</option>
          <option value="sec232">Section 232 (9903.82.09)</option>
          <option value="high">High Duty (≥ 35%)</option>
        </select>
      </div>
      <div class="text-xs text-slate-400">Showing <strong id="tblCount" class="text-white">60</strong> of 60 SKUs · Click any SKU name to open its interactive calculator.</div>
      <div class="overflow-x-auto">
        <table class="w-full text-xs text-left border-collapse">
          <thead>
            <tr class="text-slate-400 border-b border-slate-800">
              <th class="py-2 pr-3">Product</th>
              <th class="py-2 px-2">HTS Code</th>
              <th class="py-2 px-2">MFN</th>
              <th class="py-2 px-2">Sec 301</th>
              <th class="py-2 px-2">9903.05.31</th>
              <th class="py-2 px-2">Sec 232</th>
              <th class="py-2 px-2 text-right">Dec 2026 Total</th>
              <th class="py-2 pl-2 text-right">1688 EXW</th>
            </tr>
          </thead>
          <tbody id="tblBody"></tbody>
        </table>
      </div>
    </section>

    <section class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 space-y-3">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <h2 class="text-base font-extrabold text-white">&lt;/&gt; Embed Free 2026 China Tariff Calculator Widget</h2>
        <button type="button" id="copyEmbedBtn" class="px-3 py-1.5 rounded-lg bg-teal-600/25 border border-teal-500/40 text-xs font-bold text-teal-200">Copy Embed Snippet</button>
      </div>
      <p class="text-xs text-slate-300">Add a live Dec 2026 tariff &amp; 1688 landed cost calculator to your sourcing blog, agency site, or Notion/Webflow resource page—free forever.</p>
      <textarea id="embedCodeBox" rows="2" readonly class="w-full bg-slate-950 border border-slate-800 rounded-lg p-2.5 text-[11px] text-amber-200 font-mono">${esc(embedCode)}</textarea>
    </section>

    ${ctaBlockHtml('Any HTS Code', 'China Tier-1 Industrial Belts')}

    <section id="faq" class="space-y-2.5">
      <h2 class="text-lg font-extrabold text-white">Dataset FAQ</h2>
      ${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}
    </section>
  </main>
  ${footerHtml()}
  <script>
    (function () {
      var rows = ${rowsJson};
      var tbody = document.getElementById('tblBody');
      var countEl = document.getElementById('tblCount');
      function render() {
        var q = (document.getElementById('tblSearch').value || '').toLowerCase();
        var cat = document.getElementById('tblCat').value;
        var flt = document.getElementById('tblFilter').value;
        var out = rows.filter(function (r) {
          if (cat && r.category !== cat) return false;
          if (flt === 'exempt86' && r.forcedLaborCode.indexOf('9903.05.86') === -1) return false;
          if (flt === 'sec232' && r.sec232Pct <= 0) return false;
          if (flt === 'high' && r.totalActiveDutyPct < 35) return false;
          if (q) {
            var blob = (r.product + ' ' + r.htsCode + ' ' + r.category + ' ' + r.forcedLaborCode + ' ' + r.sec232Code + ' ' + r.industrialBelt + ' ' + r.arbitrageNote).toLowerCase();
            if (blob.indexOf(q) === -1) return false;
          }
          return true;
        });
        countEl.textContent = out.length;
        tbody.innerHTML = out.map(function (r) {
          var badge = r.totalActiveDutyPct >= 35 ? 'text-rose-300' : (r.totalActiveDutyPct <= 17 ? 'text-emerald-300' : 'text-teal-300');
          var flLabel = r.forcedLaborPct > 0 ? '+' + r.forcedLaborPct + '%' : (r.forcedLaborCode.indexOf('86') !== -1 ? '0% (.86)' : '0% (.90)');
          var s232Label = r.sec232Pct > 0 ? '+' + r.sec232Pct + '%' : '—';
          return '<tr class="border-t border-slate-800/70 hover:bg-slate-800/40">' +
            '<td class="py-2 pr-3"><a href="' + r.calculatorUrl.replace('https://www.nexuschinabiz.com', '') + '" class="font-semibold text-white hover:text-teal-300">' + r.product + '</a><div class="text-[10px] text-slate-400">' + r.industrialBelt + '</div></td>' +
            '<td class="py-2 px-2 font-mono text-teal-300 whitespace-nowrap">' + r.htsCode + '</td>' +
            '<td class="py-2 px-2">' + r.mfnBasePct + '%</td>' +
            '<td class="py-2 px-2">' + r.sec301ListPct + '%</td>' +
            '<td class="py-2 px-2 whitespace-nowrap">' + flLabel + '</td>' +
            '<td class="py-2 px-2">' + s232Label + '</td>' +
            '<td class="py-2 px-2 text-right font-extrabold ' + badge + '">' + r.totalActiveDutyPct.toFixed(1) + '%</td>' +
            '<td class="py-2 pl-2 text-right text-slate-300 whitespace-nowrap">¥' + r.benchmarkExwRmb + ' ($' + r.benchmarkExwUsd.toFixed(2) + ')</td>' +
          '</tr>';
        }).join('');
      }
      document.getElementById('tblSearch').addEventListener('input', render);
      document.getElementById('tblCat').addEventListener('change', render);
      document.getElementById('tblFilter').addEventListener('change', render);
      document.getElementById('copyEmbedBtn').addEventListener('click', function () {
        var box = document.getElementById('embedCodeBox');
        if (navigator.clipboard) navigator.clipboard.writeText(box.value);
        this.textContent = 'Copied ✓';
      });
      render();
    })();
  </script>
</body>
</html>`;
}

function build9903Page() {
  const slug = 'hts-9903-05-31-china-tariff-calculator';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ['What is HTS 9903.05.31 effective July 24, 2026?', 'HTS 9903.05.31 is the Chapter 99 heading implementing USTR’s Section 301 Forced Labor action on Chinese-origin imports (U.S. Note 52 / CSMS 69326983). Since July 24, 2026, it adds a 12.5% ad valorem surcharge on top of MFN and legacy Section 301 tariffs unless an explicit exemption (9903.05.85–.92) applies.'],
    ['Which Chinese products are exempt from 9903.05.31?', 'Major exclusions sit under 9903.05.86 (Note 52(b): e.g. 8517.62.00 smart rings/wireless data gear, 8517.13 smartphones, 8471 computers, 8523.51 flash cards) and 9903.05.90 (Note 52(f): products already subject to listed Section 232 duties like 9903.82.09).'],
    ['Did Section 122 temporary tariffs expire?', 'Yes. The temporary 10% Section 122 surcharge (effective February 24, 2026) expired at 12:01 a.m. EDT on July 24, 2026—the exact hour heading 9903.05.31 took effect.'],
    ['What changes on January 5, 2027 for DDP shipments?', 'Under CBP’s interim final rule taking effect January 5, 2027, a foreign Importer of Record (common in Chinese DDP shipping) must be a validated CTPAT participant or clear through a CTPAT-validated licensed US customs broker.']
  ];
  const ldGraph = [
    ORG_SCHEMA,
    { '@type': 'WebApplication', name: 'HTS 9903.05.31 China Tariff Calculator (2027)', url: canonical, applicationCategory: 'BusinessApplication', operatingSystem: 'All', dateModified: UPDATED, offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' } },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  return `${headHtml({
    title: 'HTS 9903.05.31 Calculator (2027): +12.5% & Exemptions',
    description: 'Calculate exact 2027 China duties under HTS 9903.05.31 (+12.5%, eff. July 24, 2026). Check 9903.05.86 & 9903.05.90 exemptions + CSMS 69326983 rules.',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-3">
      <div class="text-xs font-bold text-amber-400 uppercase tracking-wider">Effective July 24, 2026 · CSMS 69326983 · U.S. Note 52</div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">HTS 9903.05.31 China Tariff Calculator &amp; Exemption Guide (2027)</h1>
      <div class="bg-slate-900 border-l-4 border-amber-400 rounded-r-xl p-4 sm:p-5 text-sm text-slate-200 leading-relaxed">
        <strong>TL;DR:</strong> Since <strong>July 24, 2026</strong>, Chinese-origin goods entered into the United States owe an extra <strong>+12.5% ad valorem</strong> tariff under Chapter 99 heading <strong>9903.05.31</strong>, stacked additively on Column 1 MFN and 2018 Section 301 Lists (7.5% or 25%). Exempt exceptions: <strong>9903.05.86</strong> (Note 52(b) tech/network goods such as 8517.62.00) and <strong>9903.05.90</strong> (listed Section 232 metal goods).
      </div>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-4">
      <h2 class="text-lg font-extrabold text-white">Instant 9903.05.31 Stack Simulator</h2>
      <div class="grid grid-cols-1 sm:grid-cols-4 gap-3 text-xs">
        <div>
          <label for="cVal" class="block font-semibold text-slate-300 mb-1">Declared Value ($ USD)</label>
          <input id="cVal" type="number" value="10000" step="500" class="c99 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div>
          <label for="cMfn" class="block font-semibold text-slate-300 mb-1">Base MFN (%)</label>
          <input id="cMfn" type="number" value="2.0" step="0.1" class="c99 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div>
          <label for="c301" class="block font-semibold text-slate-300 mb-1">2018 Sec 301 List</label>
          <select id="c301" class="c99 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold">
            <option value="0">List 4B / Excluded (0%)</option>
            <option value="7.5" selected>List 4A · 9903.88.15 (7.5%)</option>
            <option value="25">Lists 1–3 · 9903.88.01–03 (25%)</option>
          </select>
        </div>
        <div>
          <label for="cReg" class="block font-semibold text-slate-300 mb-1">Note 52 Status</label>
          <select id="cReg" class="c99 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold">
            <option value="std" selected>Standard China (+12.5% 9903.05.31)</option>
            <option value="ex86">Exempt: 9903.05.86 (Note 52(b))</option>
            <option value="ex90">Sec 232: 9903.82.09 (+25%) + 9903.05.90</option>
          </select>
        </div>
      </div>
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 pt-2 text-xs">
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5"><div class="text-slate-400">Total Duty Rate</div><div id="rRate" class="text-2xl font-extrabold text-teal-300 mt-1">22.0%</div></div>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5"><div class="text-slate-400">9903.05.31 / Sec 232</div><div id="rSurch" class="text-2xl font-extrabold text-amber-300 mt-1">$1,250</div></div>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-3.5"><div class="text-slate-400">MPF + Ocean HMF (~0.47%)</div><div id="rFees" class="text-2xl font-extrabold text-slate-200 mt-1">$47</div></div>
        <div class="bg-slate-950 border border-rose-500/30 rounded-xl p-3.5"><div class="text-slate-400">Total Customs Bill</div><div id="rTotal" class="text-2xl font-extrabold text-white mt-1">$2,247</div></div>
      </div>
    </section>

    <section class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-3 text-xs sm:text-sm text-slate-300 leading-relaxed">
      <h2 class="text-lg font-extrabold text-white">All 8 General Exemptions (9903.05.85–9903.05.92)</h2>
      <ul class="grid grid-cols-1 md:grid-cols-2 gap-2.5">
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.85:</strong> In-transit goods loaded before July 24 &amp; entered before July 28, 2026 (window closed).</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-emerald-300">9903.05.86:</strong> Listed Note 52(b) products (incl. 8517.62.00 smart rings, 8517.13 smartphones, 8471 PCs, 8523.51 flash cards).</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.87:</strong> Specific described products per Note 52(c).</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.88:</strong> Civil aircraft and parts.</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.89:</strong> Pharmaceutical application articles.</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-emerald-300">9903.05.90:</strong> Covered Section 232 articles (9903.82 steel/aluminum/copper, wood 9903.76, vehicles, semis).</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.91:</strong> Humanitarian donations.</li>
        <li class="bg-slate-950 border border-slate-800 rounded-lg p-3"><strong class="text-slate-200">9903.05.92:</strong> Informational materials (books, printed media).</li>
      </ul>
      <div class="pt-2 text-xs text-slate-400">2026–2027 Compliance Watch: <strong class="text-white">January 5, 2027 CBP Foreign Importer of Record Rule</strong> — check whether your U.S. LLC or Chinese DDP forwarder triggers CTPAT broker requirements (<a href="/cbp-foreign-ior-ctpat-2027-checker" class="text-teal-400 hover:underline">Run Free Jan 5 IOR Checker →</a>).</div>
    </section>

    ${ctaBlockHtml('9903.05.31 / Note 52', 'Verified China Factories')}
    <section id="faq" class="space-y-2.5">${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}</section>
    ${relatedLinksHtml(['cbp-foreign-ior-ctpat-2027-checker', 'china-section-301-tariff-hts-calculator', 'section-232-9903-82-09-vs-9903-05-90-exemption', '2026-us-china-tariff-stacking-table', '1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage', '1688-smart-watch-fitness-tracker-hts-8517-tariff-guide'])}
  </main>
  ${footerHtml()}
  <script>
    (function () {
      function calc() {
        var val = parseFloat(document.getElementById('cVal').value) || 0;
        var mfn = parseFloat(document.getElementById('cMfn').value) || 0;
        var s301 = parseFloat(document.getElementById('c301').value) || 0;
        var reg = document.getElementById('cReg').value;
        var surch = reg === 'std' ? 12.5 : (reg === 'ex90' ? 25.0 : 0.0);
        var rate = mfn + s301 + surch;
        var duty = val * (rate / 100);
        var surchUsd = val * (surch / 100);
        var fees = val * 0.004714;
        document.getElementById('rRate').textContent = rate.toFixed(1) + '%';
        document.getElementById('rSurch').textContent = '$' + Math.round(surchUsd).toLocaleString();
        document.getElementById('rFees').textContent = '$' + Math.round(fees).toLocaleString();
        document.getElementById('rTotal').textContent = '$' + Math.round(duty + fees).toLocaleString();
      }
      document.querySelectorAll('.c99').forEach(function (el) { el.addEventListener('input', calc); el.addEventListener('change', calc); });
      calc();
    })();
  </script>
</body>
</html>`;
}

function buildCoffeeArbitragePage() {
  const slug = '1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ['Why is an electric coffee grinder 24.5% cheaper in US duty than a manual grinder?', 'Electric domestic food/coffee grinders classify under HTS 8509.40.00 (4.2% MFN + 0% List 4B + 12.5% 9903.05.31 = 16.7% total in Dec 2026). Hand-operated mechanical coffee grinders fall under HTS 8210.00.00 (3.7% MFN + 25.0% List 3 + 12.5% 9903.05.31 = 41.2% total)—a 24.5 percentage-point gap!'],
    ['How much money does this save on a 500-unit coffee grinder batch?', 'At $10 declared value per unit ($5,000 batch), switching from manual (41.2% = $2,060 duty) to USB-C electric (16.7% = $835 duty) saves $1,225 in customs duties alone on one small starter order.'],
    ['What certifications do USB-C ceramic coffee grinders require?', 'Include UN38.3 lithium battery report + MSDS for air/sea DG shipping, FCC Part 15B EMC test for the DC motor PCB, and FDA/LFGB food-contact tests for stainless hopper and ceramic burr.'],
    ['Where are China’s best 1688 coffee grinder factories?', 'Electric USB-C burr grinders cluster in Shunde (Foshan, Guangdong) and Cixi (Ningbo, Zhejiang); CNC aluminum hand grinders cluster in Yongkang (Zhejiang) and Yangjiang (Guangdong).']
  ];
  const ldGraph = [
    ORG_SCHEMA,
    { '@type': 'WebApplication', name: 'Coffee Grinder Tariff Arbitrage Calculator (HTS 8509.40 vs 8210.00)', url: canonical, applicationCategory: 'BusinessApplication', operatingSystem: 'All', dateModified: UPDATED, offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' } },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  return `${headHtml({
    title: 'Coffee Grinder HS 8509 vs 8210: 16.7% vs 41.2% (2027)',
    description: 'Electric coffee grinders (8509.40 = 16.7%) beat manual grinders (8210.00 = 41.2%) by 24.5% in 2027 US China duty. Run side-by-side 1688 margin math.',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-3">
      <div class="text-xs font-bold text-emerald-400 uppercase tracking-wider">Verified 2026 Tariff Arbitrage · 24.5% Duty Gap</div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">Coffee Grinder HTS 8509.40 (16.7%) vs. 8210.00 (41.2%) Arbitrage</h1>
      <div class="bg-slate-900 border-l-4 border-emerald-400 rounded-r-xl p-4 sm:p-5 text-sm text-slate-200 leading-relaxed">
        <strong>Dec 2026 Verdict:</strong> A USB-C electric ceramic-burr coffee grinder from China classifies under <strong>HTS 8509.40.00</strong> and pays <strong>16.7% total US duty</strong> (4.2% MFN + 0% List 4B + 12.5% 9903.05.31). A manual hand-crank grinder falls under <strong>HTS 8210.00.00</strong> at <strong>41.2% total duty</strong> (3.7% MFN + 25.0% List 3 + 12.5% 9903.05.31)—<strong>24.5% higher duty</strong> on an often higher EXW cost.
      </div>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-5">
      <h2 class="text-lg font-extrabold text-white">Side-by-Side Batch Profit Calculator</h2>
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
        <div><label for="gQty" class="block font-semibold text-slate-300 mb-1">Batch Qty (Units)</label><input id="gQty" type="number" value="500" step="50" class="cg w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" /></div>
        <div><label for="gRmbE" class="block font-semibold text-slate-300 mb-1">Electric 1688 EXW (¥)</label><input id="gRmbE" type="number" value="35" step="1" class="cg w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" /></div>
        <div><label for="gRmbM" class="block font-semibold text-slate-300 mb-1">Manual 1688 EXW (¥)</label><input id="gRmbM" type="number" value="38" step="1" class="cg w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" /></div>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="bg-slate-950 border-2 border-emerald-500/50 rounded-xl p-4 space-y-2 text-xs">
          <div class="font-bold text-emerald-400 text-sm">Electric Grinder · HTS 8509.40.00 (16.7%)</div>
          <div class="flex justify-between"><span>Unit EXW (@ 6.71 FX):</span><strong id="eExw">$5.22</strong></div>
          <div class="flex justify-between"><span>Unit US Duty (4.2% + 0% + 12.5%):</span><strong id="eDuty" class="text-emerald-300">$0.87</strong></div>
          <div class="flex justify-between border-t border-slate-800 pt-2"><span>Total Batch Duty Paid:</span><strong id="eBatchDuty" class="text-base text-emerald-400">$435</strong></div>
        </div>
        <div class="bg-slate-950 border border-rose-500/40 rounded-xl p-4 space-y-2 text-xs">
          <div class="font-bold text-rose-300 text-sm">Manual Grinder · HTS 8210.00.00 (41.2%)</div>
          <div class="flex justify-between"><span>Unit EXW (@ 6.71 FX):</span><strong id="mExw">$5.66</strong></div>
          <div class="flex justify-between"><span>Unit US Duty (3.7% + 25% + 12.5%):</span><strong id="mDuty" class="text-rose-300">$2.33</strong></div>
          <div class="flex justify-between border-t border-slate-800 pt-2"><span>Total Batch Duty Paid:</span><strong id="mBatchDuty" class="text-base text-rose-300">$1,167</strong></div>
        </div>
      </div>
      <div class="bg-emerald-500/10 border border-emerald-500/40 rounded-xl p-4 text-center">
        <div class="text-xs text-emerald-200 font-semibold">Total Customs Duty Saved by Choosing Electric 8509.40.00:</div>
        <div id="gSave" class="text-2xl sm:text-3xl font-extrabold text-emerald-400 mt-1">$732 Saved on 500 Units</div>
      </div>
    </section>

    <section class="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 sm:p-6 space-y-3 text-xs sm:text-sm text-slate-300 leading-relaxed">
      <h2 class="text-lg font-extrabold text-white">1688 Factory Keywords &amp; QC Checklist</h2>
      <p><strong>Shunde / Cixi Electric Keyword:</strong> <code class="text-amber-200">便携电动磨豆机 陶瓷磨芯 USB充电 源头工厂</code> (target ¥30–¥45 EXW, conical ceramic burr, auto-stop empty sensor, 1,200–1,800mAh Li-ion w/ UN38.3).</p>
      <p><strong>Compliance tip:</strong> Separate spare stainless-steel manual handles/dosing cups from your main electric grinder invoice so your broker preserves HTS 8509.40.00 cleanly across entries.</p>
    </section>

    ${ctaBlockHtml('8509.40.00 vs 8210.00.00', 'Shunde & Cixi Coffee Appliance Belt')}
    <section id="faq" class="space-y-2.5">${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}</section>
    ${relatedLinksHtml(['1688-portable-espresso-coffee-maker-hts-8516-sourcing', '1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide', '1688-stainless-steel-tumbler-hts-7323-sourcing', 'hts-9903-05-31-china-tariff-calculator', '2026-us-china-tariff-stacking-table', '1688-factory-verification-guide'])}
  </main>
  ${footerHtml()}
  <script>
    (function () {
      var fx = 6.71;
      function run() {
        var q = parseFloat(document.getElementById('gQty').value) || 0;
        var eExw = (parseFloat(document.getElementById('gRmbE').value) || 0) / fx;
        var mExw = (parseFloat(document.getElementById('gRmbM').value) || 0) / fx;
        var eD = eExw * 0.167, mD = mExw * 0.412;
        document.getElementById('eExw').textContent = '$' + eExw.toFixed(2);
        document.getElementById('eDuty').textContent = '$' + eD.toFixed(2);
        document.getElementById('eBatchDuty').textContent = '$' + Math.round(eD * q).toLocaleString();
        document.getElementById('mExw').textContent = '$' + mExw.toFixed(2);
        document.getElementById('mDuty').textContent = '$' + mD.toFixed(2);
        document.getElementById('mBatchDuty').textContent = '$' + Math.round(mD * q).toLocaleString();
        document.getElementById('gSave').textContent = '$' + Math.round((mD - eD) * q).toLocaleString() + ' Saved on ' + q + ' Units';
      }
      document.querySelectorAll('.cg').forEach(function (el) { el.addEventListener('input', run); });
      run();
    })();
  </script>
</body>
</html>`;
}

function buildSec232Page() {
  const slug = 'section-232-9903-82-09-vs-9903-05-90-exemption';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ['Does a steel product pay both 25% Section 232 and 12.5% 9903.05.31?', 'No. Under U.S. Note 52(f) and heading 9903.05.90, products already subject to covered Section 232 metal duties (including 9903.82.09 at 25%) are exempt from the +12.5% July 24, 2026 forced-labor tariff (9903.05.31).'],
    ['Does 9903.82.09 apply to the full customs value or just metal weight?', 'Under the June 2026 proclamation adjustments (Annex I-B), 9903.82.09 applies 25% ad valorem to the FULL customs value of listed derivative steel, aluminum, and copper articles.'],
    ['What is the Dec 2026 China duty on magnetic spice racks (7323.99.90.80)?', '3.4% MFN + 25.0% Section 301 List 3 (9903.88.03) + 25.0% Section 232 (9903.82.09) + 0.0% forced-labor (9903.05.90 exempt) = 53.4% total duty.'],
    ['Can moving steel kitchenware production to Vietnam avoid Section 232?', 'Generally no—Section 232 follows the article classification rather than solely China origin (unless made of US-melted-and-poured steel).']
  ];
  const ldGraph = [
    ORG_SCHEMA,
    {
      '@type': 'WebApplication',
      name: '9903.05.90 Exemption & Section 232 (9903.82.09) Savings Calculator',
      url: canonical,
      applicationCategory: 'BusinessApplication',
      operatingSystem: 'All',
      dateModified: UPDATED,
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
      sameAs: [
        'https://www.linkedin.com/pulse/section-232-99038209-vs-99030590-2027-stop-overpaying-kevin-zhang-wm4xc',
        'https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset/blob/main/docs/section-232-9903-82-09-vs-9903-05-90-guide.md',
        'https://nexuschinabiz.substack.com/p/the-3-biggest-us-china-tariff-calculation'
      ]
    },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  return `${headHtml({
    title: '9903.05.90 Exemption: Sec 232 (9903.82.09) 27% Not 39.5%',
    description: 'Stop overpaying 12.5%! Free 2027 9903.05.90 calculator: covered Sec 232 steel/aluminum derivatives (9903.82.09 +25%) are exempt from 9903.05.31 (+12.5%).',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-3">
      <div class="text-xs font-bold text-rose-400 uppercase tracking-wider">U.S. Note 52(f) Non-Stacking Rule · Verified for 2027</div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">Section 232 (9903.82.09) vs. 9903.05.90 Exemption Calculator (2027)</h1>
      <div class="bg-slate-900 border-l-4 border-rose-400 rounded-r-xl p-4 sm:p-5 text-sm text-slate-200 leading-relaxed">
        <strong>Stop Overpaying 12.5%:</strong> Many outdated calculators naively add 25% Section 232 <em>plus</em> 12.5% 9903.05.31. Under <strong>U.S. Note 52(f) / heading 9903.05.90</strong>, covered steel, aluminum, and copper derivatives subject to <strong>9903.82.09 (+25% full value)</strong> are <strong>legally exempt</strong> from 9903.05.31 (+12.5%).
      </div>
    </section>

    <section id="sec232-calc" class="bg-slate-900 border-2 border-teal-500/50 rounded-2xl p-5 sm:p-6 shadow-xl space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <span class="text-[11px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">Interactive 9903.05.90 Savings Calculator · Zero Login</span>
          <h2 class="text-lg sm:text-xl font-extrabold text-white mt-1">Calculate Your 12.5% Non-Stacking Duty Savings</h2>
        </div>
        <span class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">9903.05.90 Exempts +12.5%</span>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
        <div class="sm:col-span-2">
          <label for="s232Preset" class="block font-semibold text-slate-300 mb-1">Select Covered Section 232 Metal Derivative SKU (or Custom)</label>
          <select id="s232Preset" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold">
            <option value="7323.93.00|2.0|0|25|9903.82.09" selected>304 Steel Tumbler / Gooseneck Kettle · HTS 7323.93.00 (2.0% MFN, 0% 301, +25% 232)</option>
            <option value="8302.50.00.00|0.0|25|25|9903.82.09">CNC Aluminum Laptop Stand · HTS 8302.50.00.00 (0.0% MFN, 25% List 3, +25% 232)</option>
            <option value="7323.99.90.80|3.4|25|25|9903.82.09">Magnetic Steel Spice Rack (4-Pk) · HTS 7323.99.90.80 (3.4% MFN, 25% List 3, +25% 232)</option>
            <option value="9403.20.00|0.0|25|15|9903.82.10">Aluminum Folding Camp Table · HTS 9403.20.00 (0.0% MFN, 25% List 3, +15% 9903.82.10)</option>
            <option value="custom|2.0|0|25|9903.82.09">Custom Covered Sec 232 Article (Edit MFN &amp; Sec 301 Below)</option>
          </select>
        </div>
        <div>
          <label for="s232Val" class="block font-semibold text-slate-300 mb-1">Shipment Customs Value ($ USD)</label>
          <input id="s232Val" type="number" value="10000" step="500" min="0" class="s232-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label for="s232Mfn" class="block font-semibold text-slate-300 mb-1">Base MFN (%)</label>
            <input id="s232Mfn" type="number" value="2.0" step="0.1" min="0" class="s232-in s232-custom w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" />
          </div>
          <div>
            <label for="s232301" class="block font-semibold text-slate-300 mb-1">2018 Sec 301</label>
            <select id="s232301" class="s232-in s232-custom w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold">
              <option value="0" selected>0% (List 4B / Excl.)</option>
              <option value="7.5">7.5% (List 4A)</option>
              <option value="25">25% (Lists 1–3)</option>
            </select>
          </div>
        </div>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-xs">
        <div class="bg-slate-950 border border-rose-500/40 rounded-xl p-3.5">
          <div class="text-slate-400">Wrong Double-Stacked Duty</div>
          <div id="s232WrongRate" class="text-2xl font-extrabold text-rose-300 mt-1">39.5%</div>
          <div id="s232WrongDuty" class="text-xs text-slate-400 mt-1">$3,950 customs duty (if 9903.05.31 stacked)</div>
        </div>
        <div class="bg-slate-950 border border-teal-500/50 rounded-xl p-3.5">
          <div class="text-slate-400">Correct 2027 Duty (w/ 9903.05.90)</div>
          <div id="s232RightRate" class="text-2xl font-extrabold text-teal-300 mt-1">27.0%</div>
          <div id="s232RightDuty" class="text-xs text-slate-400 mt-1">$2,700 duty (+ $47 est. MPF/HMF)</div>
        </div>
        <div class="bg-emerald-500/10 border border-emerald-500/40 rounded-xl p-3.5">
          <div class="text-emerald-200 font-semibold">12.5% Overpayment Saved</div>
          <div id="s232Saved" class="text-2xl font-extrabold text-emerald-400 mt-1">$1,250</div>
          <div class="text-xs text-emerald-200 mt-1">Claim 9903.05.90 on CBP Form 7501</div>
        </div>
      </div>
      <div id="s232BrokerLine" class="bg-slate-950 border border-slate-800 rounded-xl p-3 text-xs text-slate-300 font-mono">
        Filing Stack: 7323.93.00 (2.0% MFN) + 9903.82.09 (+25.0% Sec 232) + 9903.05.90 (0% Exempt from 9903.05.31)
      </div>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 overflow-x-auto">
      <h2 class="text-lg font-extrabold text-white mb-3">Verified 2027 Metal Derivative Duty Stacks</h2>
      <table class="w-full text-xs text-left border-collapse">
        <thead>
          <tr class="text-slate-400 border-b border-slate-800">
            <th class="py-2 pr-3">Product</th>
            <th class="py-2 px-2">HTS Code</th>
            <th class="py-2 px-2">MFN</th>
            <th class="py-2 px-2">Sec 301 List</th>
            <th class="py-2 px-2">Sec 232 (Note 16)</th>
            <th class="py-2 px-2">9903.05.31</th>
            <th class="py-2 pl-2 text-right">Correct Total</th>
          </tr>
        </thead>
        <tbody>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">304 Steel Tumbler / Gooseneck Kettle</td><td class="py-2.5 px-2 font-mono text-teal-300">7323.93.00</td><td class="py-2.5 px-2">2.0%</td><td class="py-2.5 px-2">0.0% (4B)</td><td class="py-2.5 px-2 text-rose-300 font-bold">+25.0% (.09)</td><td class="py-2.5 px-2 text-emerald-300">0% (9903.05.90)</td><td class="py-2.5 pl-2 text-right font-extrabold text-white">27.0%</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">CNC Aluminum Laptop Stand</td><td class="py-2.5 px-2 font-mono text-teal-300">8302.50.00.00</td><td class="py-2.5 px-2">0.0%</td><td class="py-2.5 px-2">25.0% (List 3)</td><td class="py-2.5 px-2 text-rose-300 font-bold">+25.0% (.09)</td><td class="py-2.5 px-2 text-emerald-300">0% (9903.05.90)</td><td class="py-2.5 pl-2 text-right font-extrabold text-white">50.0%</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">Aluminum Folding Camp Table</td><td class="py-2.5 px-2 font-mono text-teal-300">9403.20.00</td><td class="py-2.5 px-2">0.0%</td><td class="py-2.5 px-2">25.0% (List 3)</td><td class="py-2.5 px-2 text-rose-300 font-bold">+15.0% (.10)</td><td class="py-2.5 px-2 text-emerald-300">0% (9903.05.90)</td><td class="py-2.5 pl-2 text-right font-extrabold text-white">40.0%</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">Magnetic Steel Spice Rack (4-Pk)</td><td class="py-2.5 px-2 font-mono text-teal-300">7323.99.90.80</td><td class="py-2.5 px-2">3.4%</td><td class="py-2.5 px-2">25.0% (List 3)</td><td class="py-2.5 px-2 text-rose-300 font-bold">+25.0% (.09)</td><td class="py-2.5 px-2 text-emerald-300">0% (9903.05.90)</td><td class="py-2.5 pl-2 text-right font-extrabold text-rose-300">53.4%</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">Vacuum Insulated Flask (Compare)</td><td class="py-2.5 px-2 font-mono text-teal-300">9617.00.10</td><td class="py-2.5 px-2">7.2%</td><td class="py-2.5 px-2">0.0% (4B)</td><td class="py-2.5 px-2 text-slate-400">0.0%</td><td class="py-2.5 px-2 text-amber-300">+12.5%</td><td class="py-2.5 pl-2 text-right font-extrabold text-white">19.7%</td></tr>
        </tbody>
      </table>
      <p class="text-[11px] text-slate-400 mt-3">Source: USITC HTS Rev 24, Chapter 99 U.S. Note 16 (9903.82.09 / 9903.82.10), and U.S. Note 52(f). Verify whether a metal-containing product is explicitly listed under Note 16 before claiming 9903.05.90.</p>
    </section>

    ${ctaBlockHtml('Sec 232 / 9903.82.09', 'Yongkang & Dongguan Metal Plants')}
    <section id="faq" class="space-y-2.5">${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}</section>
    ${relatedLinksHtml(['cbp-foreign-ior-ctpat-2027-checker', '1688-stainless-steel-tumbler-hts-7323-sourcing', '1688-gardening-tools-planter-pots-hts-8201-sourcing-guide', 'hts-9903-05-31-china-tariff-calculator', '2026-us-china-tariff-stacking-table', 'china-section-301-tariff-hts-calculator'])}
  </main>
  ${footerHtml()}
  <script>
    (function () {
      var presetEl = document.getElementById('s232Preset');
      var valEl = document.getElementById('s232Val');
      var mfnEl = document.getElementById('s232Mfn');
      var s301El = document.getElementById('s232301');
      function updateCalc() {
        var val = Math.max(0, parseFloat(valEl.value) || 0);
        var mfn = Math.max(0, parseFloat(mfnEl.value) || 0);
        var s301 = Math.max(0, parseFloat(s301El.value) || 0);
        var parts = (presetEl.value || 'custom|2.0|0|25|9903.82.09').split('|');
        var sec232 = parseFloat(parts[3]) || 25.0;
        var sec232Code = parts[4] || '9903.82.09';
        var rightRate = mfn + s301 + sec232;
        var wrongRate = rightRate + 12.5;
        var rightDuty = val * (rightRate / 100);
        var wrongDuty = val * (wrongRate / 100);
        var saved = val * 0.125;
        var fees = val * 0.004714;
        var hts = parts[0];
        var htsLabel = hts === 'custom' ? 'Covered HTS' : hts;
        var s301Label = s301 > 0 ? ' + ' + s301.toFixed(1) + '% Sec 301' : '';
        document.getElementById('s232WrongRate').textContent = wrongRate.toFixed(1) + '%';
        document.getElementById('s232WrongDuty').textContent = '$' + Math.round(wrongDuty).toLocaleString() + ' customs duty (if 9903.05.31 stacked)';
        document.getElementById('s232RightRate').textContent = rightRate.toFixed(1) + '%';
        document.getElementById('s232RightDuty').textContent = '$' + Math.round(rightDuty).toLocaleString() + ' duty (+ $' + Math.round(fees).toLocaleString() + ' est. MPF/HMF)';
        document.getElementById('s232Saved').textContent = '$' + Math.round(saved).toLocaleString();
        document.getElementById('s232BrokerLine').textContent = 'Filing Stack: ' + htsLabel + ' (' + mfn.toFixed(1) + '% MFN' + s301Label + ') + ' + sec232Code + ' (+' + sec232.toFixed(1) + '% Sec 232) + 9903.05.90 (0% Exempt from 9903.05.31)';
      }
      presetEl.addEventListener('change', function () {
        var parts = presetEl.value.split('|');
        if (parts[0] !== 'custom') {
          mfnEl.value = parts[1];
          s301El.value = parts[2];
        }
        updateCalc();
      });
      document.querySelectorAll('.s232-custom').forEach(function (el) {
        el.addEventListener('input', function () { presetEl.value = 'custom|2.0|0|25|9903.82.09'; updateCalc(); });
        el.addEventListener('change', function () { presetEl.value = 'custom|2.0|0|25|9903.82.09'; updateCalc(); });
      });
      valEl.addEventListener('input', updateCalc);
      updateCalc();
    })();
  </script>
</body>
</html>`;
}

function buildCbpIor2027Page() {
  const slug = 'cbp-foreign-ior-ctpat-2027-checker';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ["What changes on January 5, 2027 under CBP's Foreign Importer of Record rule?", "Issued under Executive Order 14411 (91 FR 70005, new 19 CFR Part 110 and amended Parts 111, 141, 142, 171), every consumption entry must declare U.S. vs. Foreign IOR status, and non-CTPAT foreign IORs must clear via a CTPAT-validated licensed U.S. customs broker. Per CBP's December 11, 2026 CSMS #70652318 update, ACE issues warning messages instead of rejections through May 5, 2027 and temporarily allows CTPAT-certified brokers."],
    ["Does a foreign-owned U.S. LLC qualify as a U.S. Importer of Record in 2027?", "Not automatically. Under 19 CFR 110.2, having a U.S. address, EIN, or LLC is no longer enough. A U.S. business entity must be located and organized in the U.S. AND either have at least 51% beneficial ownership and control by U.S. citizens or lawful permanent residents, OR maintain direct ownership (not a lease or holding company) of unencumbered U.S. real property worth at least 100% of prior-year entered value or $20 million, whichever is greater."],
    ["How does the January 5, 2027 rule affect Chinese DDP freight forwarders?", "Under 19 CFR 141.21(b)(2), if a non-CTPAT foreign DDP freight forwarder is not the owner or purchaser of the imported merchandise, a CTPAT-validated licensed customs broker must make entry AND act as the Importer of Record. Foreign AEO/MRA status and CTPAT validation held solely as a consolidator do not qualify; the broker must be CTPAT-validated as a licensed customs broker under 19 U.S.C. 1641."],
    ["What did CBP announce on December 11, 2026 in CSMS # 70652318?", "CBP announced transition flexibility for initial implementation: (1) foreign IORs may temporarily use either a CTPAT-certified or CTPAT-validated licensed broker pending a future application cutoff date, and (2) ACE will generate warning messages rather than rejecting entries through May 5, 2027. However, declaring U.S. vs. Foreign IOR status is still mandatory beginning January 5, 2027."],
    ["What are the 3 new mandatory data fields on CBP Forms 3461 and 7501?", "Effective January 5, 2027, entries require three fields: (1) U.S. Importer of Record (Y or N), (2) Acting on Behalf Of (Y or N when a broker lists itself as both filer and IOR), and (3) Principal on Power of Attorney (reporting the principal's SSN, EIN, or CBP-assigned number linked to CBP Form 5106 when a non-CTPAT broker acts as IOR for a principal). CBP also enforces Form 5106 accuracy under its August 19, 2026 notice and may void inaccurate IOR numbers."],
    ["Does the Foreign IOR rule apply to informal entries or change customs bonds?", "Yes, it applies to both formal consumption entries and informal consumption entries filed on CBP Form 3461 or 7501 (and electronic equivalents), excluding personal effects on CBP Form 3299. Existing continuous bond and single-entry transaction bond rules remain unchanged."]
  ];
  const ldGraph = [
    ORG_SCHEMA,
    {
      '@type': 'WebApplication',
      name: 'Jan 5, 2027 CBP Foreign IOR & CTPAT DDP Risk Checker',
      url: canonical,
      applicationCategory: 'BusinessApplication',
      operatingSystem: 'All',
      dateModified: UPDATED,
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
      sameAs: [
        'https://www.linkedin.com/pulse/january-5-2027-cbp-foreign-importer-record-ctpat-rule-kevin-zhang-gooec',
        'https://medium.com/@smartimberwolf/january-5-2027-cbp-foreign-importer-of-record-ctpat-rule-what-changes-for-foreign-owned-u-s-407dcc97ea47',
        'https://nexuschinabiz.substack.com/p/january-5-2027-cbp-foreign-importer',
        'https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset/blob/main/docs/cbp-foreign-ior-ctpat-jan-5-2027-guide.md'
      ],
      description: 'Interactive compliance checker for CBP EO 14411 Foreign Importer of Record Interim Final Rule (19 CFR Part 110, 91 FR 70005, Dec 11 2026 CSMS #70652318).'
    },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  const brokerScript = `Subject: Urgent Compliance Check — Jan 5, 2027 CBP Foreign IOR Rule (CSMS #70652318)

Hi [Broker Name],

Ahead of CBP's Foreign Importer of Record Interim Final Rule effective January 5, 2027 (19 CFR Part 110 / CSMS #70652318), could you please confirm three items for our account?

1. CTPAT Broker Status: Are you currently CTPAT-validated (Tier 2/3) or CTPAT-certified specifically as a licensed U.S. customs broker under 19 U.S.C. 1641 (not solely as a consolidator)?
2. U.S. IOR Declaration & Delay Request: Will you file a delayed-compliance request for client verification by January 5, 2027 (through May 5–6, 2027), and what ownership/asset records do you need from us to declare U.S. IOR = Y or N on Forms 3461/7501?
3. CBP Form 5106 Accuracy: Please confirm our legal name, physical address, email, and phone on Form 5106 match our current records under CBP's August 19, 2026 accuracy notice.

Thank you — please let us know before our next Q1 shipment books.`;

  const ddpScript = `王经理您好，美国海关 CBP 的境外进口商（Foreign IOR）新规将于 2027 年 1 月 5 日生效（19 CFR Part 110，含 12 月 11 日 CSMS #70652318 过渡通知，ACE 警告期到 2027 年 5 月 5 日）。请问贵司 DDP 渠道配合确认 3 点：
1. 美国清关行是否持有美国持牌报关行（Customs Broker）名下的 CTPAT Validated（Tier 2/3）或过渡期允许的 CTPAT Certified 资质？（不是仅集运商/货代类别，也不是中国 AEO）
2. 报关单 CBP Form 7501 上的 IOR（进口商抬头）具体是谁？如果贵司不是货物所有权人/买方，新规要求必须由 CTPAT 报关行担任 IOR，请问是否已备好合规方案？
3. 请同步给我们一份 FOB/EXW 报价对比（如改用我们自己的美国 IOR + 合规清关行自提），方便评估 2027 年 Q1 方案，谢谢！`;

  return `${headHtml({
    title: 'Jan 5, 2027 CBP Foreign IOR & CTPAT DDP Checker | SinoScout',
    description: 'Free Jan 5, 2027 CBP Foreign IOR & CTPAT risk checker (19 CFR 110, EO 14411, Dec 11 CSMS 70652318 phased ACE warnings to May 5, 2027) + China DDP scripts.',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-3">
      <div class="flex flex-wrap items-center gap-2 text-[11px] font-bold">
        <span class="px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-300 border border-rose-500/40">Effective Jan 5, 2027</span>
        <span class="px-2.5 py-0.5 rounded-full bg-amber-500/15 text-amber-300 border border-amber-500/30">Updated w/ Dec 11, 2026 CSMS #70652318</span>
        <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">19 CFR Part 110 · Zero Login</span>
      </div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">Jan 5, 2027 CBP Foreign IOR &amp; CTPAT DDP Risk Checker</h1>
      <div class="bg-slate-900 border-l-4 border-rose-400 rounded-r-xl p-4 sm:p-5 text-sm text-slate-200 leading-relaxed">
        <strong>Dec 11, 2026 Update (CSMS #70652318):</strong> CBP&apos;s Foreign Importer of Record rule (<strong>EO 14411 / 91 FR 70005</strong>) still takes effect <strong>January 5, 2027</strong> — requiring every Form 3461/7501 entry to declare U.S. vs. Foreign IOR status. During initial transition, CBP is temporarily allowing <strong>CTPAT-certified <em>or</em> CTPAT-validated</strong> licensed brokers, and ACE will issue <strong>warnings instead of rejections until May 5, 2027</strong>. Use the 5-step checker below to diagnose your U.S. LLC or China DDP forwarder setup in 20 seconds.
      </div>
    </section>

    <section id="ior-checker-tool" class="bg-slate-900 border-2 border-teal-500/50 rounded-2xl p-5 sm:p-6 shadow-xl space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <span class="text-[11px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">Interactive Compliance Checker · 100% Client-Side</span>
          <h2 class="text-lg sm:text-xl font-extrabold text-white mt-1">Check Your Importer of Record &amp; DDP Risk Status</h2>
        </div>
        <span id="iorClassBadge" class="px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40">CLASSIFIED AS FOREIGN IOR · 19 CFR § 110.3</span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-12 gap-5">
        <div class="md:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
          <div class="sm:col-span-2">
            <label for="iorEntity" class="block font-semibold text-slate-300 mb-1">1. Importer Entity Structure</label>
            <select id="iorEntity" class="ior-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
              <option value="china_ddp" selected>Chinese DDP Freight Forwarder / 1688 Supplier</option>
              <option value="us_foreign">U.S. LLC / Corp — Foreign-Owned (&lt;51% U.S. Citizen/LPR)</option>
              <option value="foreign_co">Foreign Entity (China / HK / UK / EU / AU / Other)</option>
              <option value="canadian_nri">Canadian Non-Resident Importer (Direct CTPAT Eligible)</option>
              <option value="us_51">U.S. LLC / Corp — ≥51% U.S. Citizen / LPR Owned &amp; Controlled</option>
            </select>
          </div>
          <div>
            <label for="iorProperty" class="block font-semibold text-slate-300 mb-1">2. Direct Unencumbered U.S. Real Property</label>
            <select id="iorProperty" class="ior-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
              <option value="no" selected>No / Leased Warehouse or Holding Co. Only</option>
              <option value="yes">Yes — ≥ max($20M, 100% Prior-Yr Entered Value)</option>
            </select>
          </div>
          <div>
            <label for="iorOwnership" class="block font-semibold text-slate-300 mb-1">3. Legal Owner / Purchaser of Goods?</label>
            <select id="iorOwnership" class="ior-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
              <option value="no" selected>No — 3rd-Party Forwarder / Consolidator</option>
              <option value="yes">Yes — Legal Owner or Purchaser</option>
            </select>
          </div>
          <div>
            <label for="iorBroker" class="block font-semibold text-slate-300 mb-1">4. Licensed U.S. Customs Broker CTPAT</label>
            <select id="iorBroker" class="ior-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
              <option value="non_ctpat" selected>Non-CTPAT / Consolidator-Only / Unknown</option>
              <option value="certified">CTPAT-Certified Broker (CSMS 70652318 Temp)</option>
              <option value="validated">CTPAT-Validated Broker (Tier 2 / Tier 3)</option>
            </select>
          </div>
          <div>
            <label for="ior5106" class="block font-semibold text-slate-300 mb-1">5. CBP Form 5106 Accuracy Check</label>
            <select id="ior5106" class="ior-in w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white">
              <option value="unverified" selected>Legacy / Unverified (Aug 19 Void Risk)</option>
              <option value="verified">Verified &amp; Current Address / Email / Phone</option>
            </select>
          </div>
        </div>

        <div class="md:col-span-5 bg-slate-950 border border-slate-800 rounded-xl p-4 space-y-3 text-xs">
          <div class="flex items-center justify-between gap-2 border-b border-slate-800 pb-2">
            <span class="text-slate-400 font-semibold uppercase tracking-wide text-[10px]">Risk Verdict</span>
            <span id="iorRiskLevel" class="font-extrabold text-rose-300">HIGH RISK — FIX BEFORE MAY 5, 2027</span>
          </div>
          <div class="grid grid-cols-3 gap-2 text-center">
            <div class="bg-slate-900 border border-slate-800 rounded-lg p-2">
              <div class="text-[10px] text-slate-400">Form 3461/7501 U.S. IOR</div>
              <div id="iorFieldFlag" class="text-sm font-extrabold text-rose-300 mt-1">N</div>
            </div>
            <div class="bg-slate-900 border border-slate-800 rounded-lg p-2">
              <div class="text-[10px] text-slate-400">CTPAT Broker Needed</div>
              <div id="iorBrokerReq" class="text-sm font-extrabold text-rose-300 mt-1">YES</div>
            </div>
            <div class="bg-slate-900 border border-slate-800 rounded-lg p-2">
              <div class="text-[10px] text-slate-400">Broker Must Be IOR</div>
              <div id="iorBrokerAsIor" class="text-sm font-extrabold text-amber-300 mt-1">YES</div>
            </div>
          </div>
          <p id="iorSummary" class="text-slate-300 leading-relaxed"></p>
          <ul id="iorActions" class="space-y-1.5 text-slate-300"></ul>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 border-t border-slate-800 pt-2">
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-4 space-y-2">
          <div class="flex items-center justify-between gap-2">
            <div class="text-xs font-bold text-white">Copyable Email to U.S. Customs Broker (EN)</div>
            <button type="button" data-copy-target="brokerScriptBox" class="px-2.5 py-1 rounded bg-teal-600 text-white text-[11px] font-bold cursor-pointer">Copy EN</button>
          </div>
          <pre id="brokerScriptBox" class="font-mono text-[11px] text-slate-300 leading-relaxed overflow-x-auto">${esc(brokerScript)}</pre>
        </div>
        <div class="bg-slate-950 border border-slate-800 rounded-xl p-4 space-y-2">
          <div class="flex items-center justify-between gap-2">
            <div class="text-xs font-bold text-white">发给中国 DDP 货代核查话术 (CN · 微信/旺旺)</div>
            <button type="button" data-copy-target="ddpScriptBox" class="px-2.5 py-1 rounded bg-emerald-600 text-white text-[11px] font-bold cursor-pointer">Copy CN</button>
          </div>
          <pre id="ddpScriptBox" class="font-mono text-[11px] text-amber-200 leading-relaxed overflow-x-auto">${esc(ddpScript)}</pre>
        </div>
      </div>
      <p class="text-[11px] text-slate-400">Reference planning tool only — not legal advice. Confirm binding IOR classification and CBP Form 7501 entries with a licensed U.S. customs broker or trade attorney. Official CBP inquiries: <a href="mailto:ForeignIOR@cbp.dhs.gov" class="text-teal-400 hover:underline">ForeignIOR@cbp.dhs.gov</a>.</p>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 overflow-x-auto">
      <h2 class="text-lg font-extrabold text-white mb-3">Official Compliance Timeline (Verified Dec 19, 2026)</h2>
      <table class="w-full text-xs text-left border-collapse">
        <thead>
          <tr class="text-slate-400 border-b border-slate-800">
            <th class="py-2 pr-3">Date</th>
            <th class="py-2 px-2">Milestone</th>
            <th class="py-2 pl-2">Operational Impact for Importers &amp; Brokers</th>
          </tr>
        </thead>
        <tbody>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-slate-300">Aug 19, 2026</td><td class="py-2.5 px-2 font-semibold text-white">Form 5106 Accuracy Notice</td><td class="py-2.5 pl-2 text-slate-300">Inaccurate/incomplete Form 5106 importer records can result in voided IOR numbers halting entry.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-slate-300">Nov 6, 2026</td><td class="py-2.5 px-2 font-semibold text-white">IFR Published (91 FR 70005)</td><td class="py-2.5 pl-2 text-slate-300">Adds 19 CFR Part 110; amends Parts 111, 141, 142 &amp; 171 under EO 14411 (Docket USCBP-2026-1387).</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-amber-300">Dec 11, 2026</td><td class="py-2.5 px-2 font-semibold text-amber-300">CSMS #70652318 Transition Relief</td><td class="py-2.5 pl-2 text-slate-300">Temporarily allows CTPAT-certified or validated brokers; sets ACE warning phase through May 5, 2027.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-rose-300 font-bold">Jan 5, 2027</td><td class="py-2.5 px-2 font-bold text-white">IFR Effective Date + Deadlines</td><td class="py-2.5 pl-2 text-slate-300">Mandatory U.S. vs. Foreign IOR declaration &amp; 3 new Form 3461/7501 fields. Public comments &amp; broker delayed-compliance requests close.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-amber-300">Jan 5 – May 5, 2027</td><td class="py-2.5 px-2 font-semibold text-white">Phased ACE Enforcement</td><td class="py-2.5 pl-2 text-slate-300">ACE generates warning messages instead of hard rejections while CBP phases in validation.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-mono text-rose-300 font-bold">May 5–6, 2027</td><td class="py-2.5 px-2 font-bold text-white">Full Broker Verification Cutoff</td><td class="py-2.5 pl-2 text-slate-300">Full 19 CFR Part 111 broker verification compliance (CBP milestone table lists May 5; delayed-compliance FAQ cites May 6).</td></tr>
        </tbody>
      </table>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 sm:p-6 overflow-x-auto">
      <h2 class="text-lg font-extrabold text-white mb-3">U.S. IOR vs. Foreign IOR — Common Disqualifiers</h2>
      <table class="w-full text-xs text-left border-collapse">
        <thead>
          <tr class="text-slate-400 border-b border-slate-800">
            <th class="py-2 pr-3">Setup / Credential</th>
            <th class="py-2 px-2">Counts as U.S. IOR or CTPAT?</th>
            <th class="py-2 pl-2">Rule Reference &amp; Reason</th>
          </tr>
        </thead>
        <tbody>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">U.S. Virtual Address / EIN / Single-Member LLC</td><td class="py-2.5 px-2 text-rose-300 font-bold">NO</td><td class="py-2.5 pl-2 text-slate-300">Entity registration alone fails 19 CFR 110.2 without ≥51% U.S. citizen/LPR control or qualifying real property.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">Leased U.S. Warehouse or Holding-Co. Property</td><td class="py-2.5 px-2 text-rose-300 font-bold">NO</td><td class="py-2.5 pl-2 text-slate-300">Must be direct unencumbered ownership by the IOR entity itself (≥ max($20M, 100% prior-yr entered value)).</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">Foreign AEO / MRA Certification (China/EU/etc.)</td><td class="py-2.5 px-2 text-rose-300 font-bold">NO</td><td class="py-2.5 pl-2 text-slate-300">Foreign AEO does NOT satisfy CBP&apos;s CTPAT validation requirement under the IFR.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">CTPAT Validation as Consolidator Only</td><td class="py-2.5 px-2 text-rose-300 font-bold">NO</td><td class="py-2.5 pl-2 text-slate-300">Must hold CTPAT status specifically as a licensed U.S. customs broker (19 U.S.C. 1641).</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">CTPAT-Certified Broker (Pending Validation)</td><td class="py-2.5 px-2 text-amber-300 font-bold">TEMP ONLY</td><td class="py-2.5 pl-2 text-slate-300">Allowed temporarily under Dec 11, 2026 CSMS #70652318 until CBP sets an application cutoff date.</td></tr>
          <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-semibold text-white">CTPAT-Validated Licensed Broker (Tier 2/3)</td><td class="py-2.5 px-2 text-emerald-300 font-bold">YES</td><td class="py-2.5 pl-2 text-slate-300">Satisfies the IFR permanently; must act as IOR if non-CTPAT foreign party is not owner/purchaser.</td></tr>
        </tbody>
      </table>
      <p class="text-[11px] text-slate-400 mt-3">Note: Only Canadian foreign importers are currently eligible for direct foreign CTPAT validation; non-Canadian foreign sellers typically rely on a CTPAT-validated licensed broker or shift to FOB/EXW with a qualifying U.S. IOR.</p>
    </section>

    ${ctaBlockHtml('Jan 5, 2027 DDP / IOR Audit', 'Direct 1688 Factories & Compliant FOB/DDP Setup')}
    <section id="faq" class="space-y-2.5">${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}</section>
    ${relatedLinksHtml(['hts-9903-05-31-china-tariff-calculator', 'section-232-9903-82-09-vs-9903-05-90-exemption', '2026-us-china-tariff-stacking-table', '1688-factory-verification-guide', '1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage', 'directory'])}
  </main>
  ${footerHtml()}
  <script>
    (function () {
      function updateIor() {
        var entity = document.getElementById('iorEntity').value;
        var prop = document.getElementById('iorProperty').value;
        var owns = document.getElementById('iorOwnership').value;
        var broker = document.getElementById('iorBroker').value;
        var f5106 = document.getElementById('ior5106').value;

        var isUsIor = (entity === 'us_51') || (entity === 'us_foreign' && prop === 'yes');
        var badge = document.getElementById('iorClassBadge');
        var risk = document.getElementById('iorRiskLevel');
        var flagEl = document.getElementById('iorFieldFlag');
        var brkEl = document.getElementById('iorBrokerReq');
        var asIorEl = document.getElementById('iorBrokerAsIor');
        var sumEl = document.getElementById('iorSummary');
        var actEl = document.getElementById('iorActions');

        var actions = [];
        var riskState = 'low';

        if (isUsIor) {
          badge.textContent = 'QUALIFIES AS U.S. IOR · 19 CFR § 110.2';
          badge.className = 'px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40';
          flagEl.textContent = 'Y';
          flagEl.className = 'text-sm font-extrabold text-emerald-300 mt-1';
          brkEl.textContent = 'No';
          brkEl.className = 'text-sm font-extrabold text-emerald-300 mt-1';
          asIorEl.textContent = 'No';
          asIorEl.className = 'text-sm font-extrabold text-emerald-300 mt-1';
          sumEl.textContent = 'Your entity meets 19 CFR 110.2 U.S. IOR criteria, but you still must declare Y on Forms 3461/7501 and supply proof to your customs broker starting Jan 5, 2027.';
          actions.push('• Prepare beneficial ownership docs (≥51% U.S. citizen/LPR) or direct unencumbered real-property title proof for broker vetting.');
          if (entity === 'us_foreign') {
            actions.push('• Monitor real-property value continuously: it must stay ≥ max($20M, 100% of prior-year entered value) with no disqualifying liens.');
          }
        } else {
          badge.textContent = 'CLASSIFIED AS FOREIGN IOR · 19 CFR § 110.3';
          badge.className = 'px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40';
          flagEl.textContent = 'N';
          flagEl.className = 'text-sm font-extrabold text-rose-300 mt-1';
          brkEl.textContent = 'YES';
          brkEl.className = 'text-sm font-extrabold text-rose-300 mt-1';
          var mustActAsIor = (owns === 'no');
          asIorEl.textContent = mustActAsIor ? 'YES' : 'No';
          asIorEl.className = mustActAsIor ? 'text-sm font-extrabold text-rose-300 mt-1' : 'text-sm font-extrabold text-emerald-300 mt-1';

          if (broker === 'validated') {
            sumEl.textContent = 'Classified as a Foreign IOR under 19 CFR 110.3. Using a CTPAT-validated licensed broker satisfies the rule permanently.';
            if (mustActAsIor) {
              riskState = 'caution';
              actions.push('• Under 19 CFR 141.21(b)(2), because this party is not the owner/purchaser, your CTPAT-validated broker MUST act as IOR on the entry.');
            }
          } else if (broker === 'certified') {
            riskState = 'caution';
            sumEl.textContent = 'Allowed TEMPORARILY under CBP Dec 11, 2026 CSMS #70652318. CTPAT-certified brokers are eligible only until CBP announces a future cutoff date.';
            actions.push('• Ask your broker in writing when their Tier 2/3 CTPAT validation will complete — or lock in a backup validated broker.');
            if (mustActAsIor) {
              actions.push('• Verify the broker will act as IOR and confirm Principal on POA reporting for CBP Forms 3461/7501.');
            }
          } else {
            riskState = 'high';
            sumEl.textContent = 'HIGH EXPOSURE: Non-CTPAT brokers (or consolidator-only CTPAT / foreign AEO) CANNOT file for a non-CTPAT foreign IOR. ACE warns Jan 5 – May 5, 2027 before full enforcement.';
            actions.push('• Switch to a CTPAT-validated licensed customs broker (19 U.S.C. 1641) OR shift China DDP lanes to FOB/EXW under a qualifying U.S. IOR.');
            if (entity === 'china_ddp') {
              actions.push('• Request an FOB/EXW quote from your 1688 factory and confirm whose EIN/IOR appears on CBP Form 7501.');
            }
            if (entity === 'canadian_nri') {
              actions.push('• Canadian non-resident importers are currently eligible to pursue direct CTPAT validation themselves.');
            }
            if (mustActAsIor) {
              actions.push('• Non-owner 3rd-party forwarders cannot act as IOR under 19 CFR 141.21(b)(2) without a CTPAT-validated broker serving as IOR.');
            }
          }
        }

        if (f5106 === 'unverified') {
          if (riskState === 'low') riskState = 'caution';
          actions.push('• Re-verify CBP Form 5106 legal name, physical address, email & phone — under the Aug 19, 2026 notice, inaccurate records can void your IOR number.');
        }

        if (riskState === 'high') {
          risk.textContent = 'HIGH RISK — FIX BEFORE MAY 5, 2027';
          risk.className = 'font-extrabold text-rose-300';
        } else if (riskState === 'caution') {
          risk.textContent = 'CAUTION — TRANSITION / ACTION NEEDED';
          risk.className = 'font-extrabold text-amber-300';
        } else {
          risk.textContent = 'LOW RISK — COMPLIANT SETUP';
          risk.className = 'font-extrabold text-emerald-300';
        }

        if (actions.length === 0) {
          actions.push('• Retain supporting IOR status records, valid Power of Attorney, and current Form 5106 confirmation on file for CBP audit.');
        }
        actEl.innerHTML = actions.map(function (t) { return '<li>' + t + '</li>'; }).join('');
      }

      var ins = document.querySelectorAll('.ior-in');
      for (var i = 0; i < ins.length; i++) {
        ins[i].addEventListener('change', updateIor);
      }
      var btns = document.querySelectorAll('[data-copy-target]');
      for (var j = 0; j < btns.length; j++) {
        btns[j].addEventListener('click', function () {
          var btn = this;
          var target = document.getElementById(btn.getAttribute('data-copy-target'));
          if (!target || !navigator.clipboard) return;
          navigator.clipboard.writeText(target.textContent).then(function () {
            var old = btn.textContent;
            btn.textContent = 'Copied!';
            setTimeout(function () { btn.textContent = old; }, 1500);
          });
        });
      }
      updateIor();
    })();
  </script>
</body>
</html>`;
}

function buildSampleDossierPage() {
  const slug = 'sample-dossier';
  const canonical = `${SITE}/${slug}`;
  const faqs = [
    ['What is included in the $199 3 Verified Direct Factories Dossier?', 'Within 48–72 hours Kevin Zhang delivers a human-verified PDF/HTML dossier covering 3 GSXT-audited 1688 direct factories (trading middlemen filtered out), real Mandarin-negotiated 100/500/1,000-unit EXW quotes, workshop verification proof, a 2027 USITC HTS duty sheet, and direct factory WeChat/1688 contacts (remote outreach, zero on-site travel fees).'],
    ['What if I only want to verify 1 supplier I already found on 1688 or Alibaba?', 'Choose our $49 Single Factory Truth Audit (24h remote delivery): send us 1 supplier URL or Chinese company name and we audit their official GSXT business license, reach out in Mandarin to confirm workshop capability, and send a Pass / Red Flag PDF verdict.'],
    ['What if SinoScout cannot find 3 genuine factories for my product?', 'You are protected by our 14-day 100% refund guarantee processed via Creem.io (Merchant of Record). Email kevin@nexuschinabiz.com for immediate refund processing.']
  ];
  const ldGraph = [
    ORG_SCHEMA,
    { '@type': 'WebPage', name: 'Sample 1688 Direct Factory Sourcing Dossier (Redacted Preview)', url: canonical, dateModified: UPDATED },
    { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }
  ];
  return `${headHtml({
    title: 'Sample 1688 Direct Factory Sourcing Dossier (2027 Preview)',
    description: 'Preview a redacted SinoScout™ human-verified 1688 sourcing dossier ($199 · 3 direct factories / $49 single audit): GSXT checks, Mandarin EXW quotes & 2027 HTS.',
    canonical, ldGraph
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-7 flex-1 w-full">
    <section class="space-y-2">
      <div class="text-xs font-bold text-emerald-400 uppercase tracking-wider">Redacted Live Preview · Human-Verified by Kevin Zhang · Remote Mandarin Outreach</div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">Sample Direct Factory Dossier: USB-C Ceramic Burr Coffee Grinder</h1>
      <p class="text-sm text-slate-300">Exact deliverable format for our <strong>$199 3-Factory Sourcing Dossier (48–72h remote)</strong>—or start with a <strong>$49 Single Factory Truth Audit (24h)</strong> or our <a href="/#free-factory-check" class="text-teal-400 hover:underline font-semibold">Free 1-Link 1688 Check</a>.</p>
    </section>

    <section class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-4">
      <h2 class="text-lg font-extrabold text-white">1. GSXT-Audited 1688 Shortlist (3 Direct Manufacturers · Zero Middlemen)</h2>
      <div class="overflow-x-auto">
        <table class="w-full text-xs text-left border-collapse">
          <thead>
            <tr class="text-slate-400 border-b border-slate-800">
              <th class="py-2 pr-3">Factory (Redacted ID)</th>
              <th class="py-2 px-2">City Belt</th>
              <th class="py-2 px-2">GSXT License (经营范围)</th>
              <th class="py-2 px-2">Repurchase</th>
              <th class="py-2 px-2">100 / 500 / 1K EXW</th>
              <th class="py-2 pl-2 text-right">Score</th>
            </tr>
          </thead>
          <tbody>
            <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-bold text-white">Foshan [REDACTED] Appliance Ltd.<div class="text-[10px] text-teal-400">Super Factory · 6,800 m² · Workshop Proof Verified</div></td><td class="py-2.5 px-2">Shunde, GD</td><td class="py-2.5 px-2 text-emerald-300">PASS (生产/研发/注塑)</td><td class="py-2.5 px-2">41%</td><td class="py-2.5 px-2 font-mono">¥38 / ¥35 / ¥32</td><td class="py-2.5 pl-2 text-right font-extrabold text-emerald-400">96/100</td></tr>
            <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-bold text-white">Ningbo Cixi [REDACTED] Tech Co.<div class="text-[10px] text-teal-400">Bull Head · 4,200 m² · Workshop Proof Verified</div></td><td class="py-2.5 px-2">Cixi, ZJ</td><td class="py-2.5 px-2 text-emerald-300">PASS (制造/加工/模具)</td><td class="py-2.5 px-2">34%</td><td class="py-2.5 px-2 font-mono">¥39 / ¥36 / ¥33.5</td><td class="py-2.5 pl-2 text-right font-extrabold text-emerald-400">91/100</td></tr>
            <tr class="border-t border-slate-800"><td class="py-2.5 pr-3 font-bold text-white">Shenzhen [REDACTED] Smart Home<div class="text-[10px] text-amber-300">Hybrid OEM · 2,100 m² · Direct Sales WeChat</div></td><td class="py-2.5 px-2">Bao'an, GD</td><td class="py-2.5 px-2 text-emerald-300">PASS (生产/装配)</td><td class="py-2.5 px-2">29%</td><td class="py-2.5 px-2 font-mono">¥41 / ¥37 / ¥34</td><td class="py-2.5 pl-2 text-right font-extrabold text-teal-300">84/100</td></tr>
          </tbody>
        </table>
      </div>
      <div class="text-[11px] text-slate-400">Disqualified during manual GSXT audit: 2 Yiwu &amp; 1 Hangzhou trading stores displaying 批发/电子商务 only (+28%–38% markup). Paid dossiers include unredacted 1688 URLs, direct Mandarin sales WeChat/phone contacts, and chat/workshop screenshots.</div>
    </section>

    <section class="grid grid-cols-1 md:grid-cols-2 gap-5">
      <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-2.5 text-xs">
        <h2 class="text-base font-extrabold text-white">2. Verified 2027 CBP Form 7501 Duty Sheet</h2>
        <div class="flex justify-between py-1 border-b border-slate-800"><span>Recommended HTS Code:</span><strong class="font-mono text-teal-300">8509.40.00</strong></div>
        <div class="flex justify-between py-1 border-b border-slate-800"><span>Column 1 MFN Base:</span><strong>4.2%</strong></div>
        <div class="flex justify-between py-1 border-b border-slate-800"><span>2018 Section 301 List 4B:</span><strong class="text-emerald-300">0.0%</strong></div>
        <div class="flex justify-between py-1 border-b border-slate-800"><span>9903.05.31 Forced Labor (July 24, 2026):</span><strong class="text-amber-300">+12.5%</strong></div>
        <div class="flex justify-between py-1 font-bold text-white"><span>Total Active Duty (vs. Manual 41.2%):</span><span class="text-emerald-400">16.7% (Saves 24.5%)</span></div>
      </div>
      <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-2.5 text-xs">
        <h2 class="text-base font-extrabold text-white">3. Direct Mandarin Outreach &amp; Verification Proof</h2>
        <div class="bg-slate-950 border border-slate-800 rounded-lg p-3 font-mono text-[11px] text-amber-200 leading-relaxed">王经理您好，我们是美国亚马逊精品卖家，计划采购USB-C陶瓷磨芯电动磨豆机（需提供UN38.3、MSDS及FCC Part 15B证书）。想先拿3台测样，达标后首单500台走盐田美森DDP。请报100/500/1000台EXW不含税底价及外箱尺寸毛重，谢谢！</div>
      </div>
    </section>

    ${ctaBlockHtml('Your Exact Product SKU', 'Verified China Manufacturing Clusters')}
    <section id="faq" class="space-y-2.5">${faqs.map(([q, a]) => `<details open class="bg-slate-900/70 border border-slate-800 rounded-xl p-4"><summary class="font-bold text-sm text-white cursor-pointer">${esc(q)}</summary><p class="text-xs sm:text-sm text-slate-300 mt-2 leading-relaxed">${esc(a)}</p></details>`).join('')}</section>
  </main>
  ${footerHtml()}
</body>
</html>`;
}

function buildDirectoryPage() {
  const slug = 'directory';
  const canonical = `${SITE}/${slug}`;
  const groups = {};
  for (const p of pages) {
    (groups[p.category] ||= []).push(p);
  }
  const groupHtml = Object.entries(groups).map(([cat, list]) => `
    <section class="space-y-3">
      <h2 class="text-base font-extrabold text-white border-b border-slate-800 pb-2">${esc(cat)}</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
        ${list.map(p => `<a href="/${p.slug}" class="block rounded-xl border border-slate-800 bg-slate-900/80 hover:border-teal-500/50 p-3.5 transition">
          <div class="flex items-center justify-between text-[10px] font-bold">
            <span class="text-teal-400 font-mono">HTS ${esc(p.hts)}</span>
            <span class="${p.activeTotalPct >= 35 ? 'text-rose-300' : 'text-emerald-300'}">${p.activeTotalPct.toFixed(1)}%</span>
          </div>
          <div class="text-xs font-bold text-white mt-1">${esc(p.productName)}</div>
          <div class="text-[11px] text-slate-400 mt-0.5">EXW ¥${p.rmb} · ${esc(p.belt.split(' (')[0].slice(0, 32))}</div>
        </a>`).join('')}
      </div>
    </section>`).join('');

  return `${headHtml({
    title: 'All 2027 US-China Tariff & 1688 Tools Directory | SinoScout',
    description: 'Browse all 36+ free SinoScout™ tools: 60-SKU 2027 US-China tariff table, 9903.05.31 calculator, Section 232 9903.05.90 guide, Jan 5 IOR checker & 1688 verifier.',
    canonical,
    ldGraph: [ORG_SCHEMA, { '@type': 'CollectionPage', name: 'SinoScout™ Full Tool Directory', url: canonical, dateModified: UPDATED }]
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-6xl mx-auto px-4 py-8 space-y-8 flex-1 w-full">
    <section class="space-y-2">
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white">All 2027 US-China Tariff &amp; 1688 Sourcing Tools</h1>
      <p class="text-sm text-slate-300">Every calculator reflects USITC HTS Rev 24, heading 9903.05.31 (+12.5%), 9903.05.86/9903.05.90 exemptions, Section 232 (9903.82.09), and the Jan 5, 2027 CBP Foreign IOR rule.</p>
    </section>
    <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
      ${Object.values(specialMeta).filter(m => m.slug !== 'directory').map(m => `<a href="/${m.slug}" class="block rounded-xl border border-teal-500/40 bg-teal-500/10 hover:bg-teal-500/15 p-4 transition"><div class="text-[10px] font-bold text-teal-300 uppercase">${esc(m.category)}</div><div class="text-sm font-extrabold text-white mt-1">${esc(m.label)}</div><div class="text-xs text-slate-300 mt-0.5">${esc(m.sub)}</div></a>`).join('')}
    </section>
    ${groupHtml}
    ${ctaBlockHtml('Any 2027 HTS Code', 'China Tier-1 Industrial Belts')}
  </main>
  ${footerHtml()}
</body>
</html>`;
}

function buildEmbedWidget() {
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Embed 2026 US-China Tariff Calculator | SinoScout™</title>
  <meta name="robots" content="noindex, follow" />
  <link rel="stylesheet" href="/assets/styles.css" />
</head>
<body class="bg-slate-950 text-slate-200 font-sans p-4">
  <div class="max-w-xl mx-auto bg-slate-900 border border-slate-700 rounded-2xl p-4 sm:p-5 space-y-4 shadow-xl">
    <div class="flex items-center justify-between gap-2 border-b border-slate-800 pb-2.5">
      <div>
        <div class="text-sm font-extrabold text-white">2026 US-China Tariff &amp; Landed Cost Widget</div>
        <div class="text-[11px] text-teal-400">Incl. 9903.05.31 (+12.5%) &amp; Sec 232 · FX 6.71</div>
      </div>
      <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-[10px] font-bold">Dec 2026</span>
    </div>
    <div class="grid grid-cols-2 gap-3 text-xs">
      <div><label for="wRmb" class="block text-slate-300 font-semibold mb-1">EXW Price (¥ RMB)</label><input id="wRmb" type="number" value="35" step="1" class="wi w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" /></div>
      <div><label for="wWt" class="block text-slate-300 font-semibold mb-1">Weight (kg)</label><input id="wWt" type="number" value="0.48" step="0.05" class="wi w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-2 text-white font-semibold" /></div>
      <div>
        <label for="wHts" class="block text-slate-300 font-semibold mb-1">Category Duty (Dec 2026)</label>
        <select id="wHts" class="wi w-full bg-slate-950 border border-slate-700 rounded-lg px-2 py-2 text-white font-semibold">
          <option value="7.5">Smart Ring 8517.62.00.90 (7.5% · .86 Exempt)</option>
          <option value="12.5">Toys 9503 / Earbuds 8518.30 (12.5% · List 4B)</option>
          <option value="15.9">Silicone Kitchenware 3924.10 (15.9% · List 4B)</option>
          <option value="16.7" selected>Electric Grinder 8509.40 (16.7%)</option>
          <option value="22.0">Sunglasses 9004.10 (22.0%)</option>
          <option value="27.0">Steel Tumbler 7323.93 (27.0% · Sec 232)</option>
          <option value="37.5">MagSafe Charger / Boxes (37.5%)</option>
          <option value="39.9">Dog Collar 4201.00.30 (39.9% · List 3)</option>
          <option value="41.2">Manual Grinder 8210.00 (41.2%)</option>
          <option value="48.2">Yoga Leggings 6104.63 (48.2%)</option>
          <option value="55.1">Travel Backpack 4202.92.31 (55.1% · List 3)</option>
        </select>
      </div>
      <div>
        <label for="wShip" class="block text-slate-300 font-semibold mb-1">DDP Freight</label>
        <select id="wShip" class="wi w-full bg-slate-950 border border-slate-700 rounded-lg px-2 py-2 text-white font-semibold">
          <option value="2.2" selected>Matson Sea ($2.20/kg)</option>
          <option value="5.8">Air DDP ($5.80/kg)</option>
        </select>
      </div>
    </div>
    <div class="grid grid-cols-3 gap-2.5 text-center pt-1">
      <div class="bg-slate-950 border border-slate-800 rounded-xl p-2.5"><div class="text-[10px] text-slate-400">EXW USD</div><div id="wExw" class="text-base font-extrabold text-white">$5.22</div></div>
      <div class="bg-slate-950 border border-slate-800 rounded-xl p-2.5"><div class="text-[10px] text-slate-400">US Duty</div><div id="wDuty" class="text-base font-extrabold text-amber-300">$0.87</div></div>
      <div class="bg-slate-950 border border-teal-500/40 rounded-xl p-2.5"><div class="text-[10px] text-slate-400">Landed Cost</div><div id="wLand" class="text-base font-extrabold text-teal-300">$7.72</div></div>
    </div>
    <div class="flex items-center justify-between text-[11px] text-slate-400 pt-2 border-t border-slate-800">
      <span>Powered by <a href="${SITE}/china-section-301-tariff-hts-calculator" target="_blank" rel="noopener" class="text-teal-400 font-bold hover:underline">SinoScout · Nexus China Biz</a></span>
      <a href="${SITE}/2026-us-china-tariff-stacking-table" target="_blank" rel="noopener" class="hover:text-white">60-SKU Table ↗</a>
    </div>
  </div>
  <script>
    (function () {
      function go() {
        var rmb = parseFloat(document.getElementById('wRmb').value) || 0;
        var wt = parseFloat(document.getElementById('wWt').value) || 0;
        var duty = parseFloat(document.getElementById('wHts').value) || 0;
        var ship = parseFloat(document.getElementById('wShip').value) || 2.2;
        var exw = rmb / 6.71;
        var d = exw * (duty / 100);
        var land = exw + d + (wt * ship) + 0.57;
        document.getElementById('wExw').textContent = '$' + exw.toFixed(2);
        document.getElementById('wDuty').textContent = '$' + d.toFixed(2);
        document.getElementById('wLand').textContent = '$' + land.toFixed(2);
      }
      document.querySelectorAll('.wi').forEach(function (el) { el.addEventListener('input', go); el.addEventListener('change', go); });
      go();
    })();
  </script>
</body>
</html>`;
}

function buildLegalPage(type) {
  if (type === 'privacy') {
    return `${headHtml({
      title: 'Privacy Policy | SinoScout™ by Nexus China Biz',
      description: 'Privacy Policy for SinoScout™ V4.0 (operated by Nexus China Biz · nexuschinabiz.com). Zero-login client-side calculators.',
      canonical: `${SITE}/privacy`,
      ldGraph: [ORG_SCHEMA]
    })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-4xl mx-auto px-4 py-10 space-y-6 flex-1 text-sm leading-relaxed">
    <h1 class="text-2xl font-extrabold text-white">Privacy Policy</h1>
    <p class="text-xs text-slate-400">Last Updated: ${UPDATED} · Operated by Nexus China Biz (nexuschinabiz.com) · ${VERSION}</p>
    <section class="space-y-3">
      <h2 class="text-lg font-bold text-white">1. Zero-Login Calculator Privacy</h2>
      <p>Our interactive 1688 factory scorer, 60-SKU dataset viewer, and USITC HTS landed cost calculators run 100% client-side in your browser. We do not require account registration or store your product pricing inputs.</p>
      <h2 class="text-lg font-bold text-white">2. Payment, Lead Form &amp; Order Data</h2>
      <p>Checkout transactions for paid remote factory verification ($49 Single Factory Truth Audit and $199 3-Factory Sourcing Dossier) are processed by Creem.io (Merchant of Record). SinoScout™ never stores credit card numbers. Email addresses and supplier links submitted via checkout or our Free 1-Link 1688 Check form are used strictly to deliver your factory audit and support via <strong>${SUPPORT_EMAIL}</strong>.</p>
      <h2 class="text-lg font-bold text-white">3. Analytics</h2>
      <p>We may enable cookie-free aggregate traffic measurement (Cloudflare Web Analytics / Microsoft Clarity) solely to monitor page performance and referral sources without cross-site ad profiling.</p>
    </section>
  </main>
  ${footerHtml()}
</body>
</html>`;
  }
  return `${headHtml({
    title: 'Terms of Service & 14-Day Refund | SinoScout™',
    description: 'Terms of Service & 14-Day Refund Policy for SinoScout™ V4.0 (operated by Nexus China Biz · nexuschinabiz.com).',
    canonical: `${SITE}/terms`,
    ldGraph: [ORG_SCHEMA]
  })}
<body class="bg-slate-950 text-slate-200 font-sans min-h-screen flex flex-col">
  ${headerHtml()}
  <main class="max-w-4xl mx-auto px-4 py-10 space-y-6 flex-1 text-sm leading-relaxed">
    <h1 class="text-2xl font-extrabold text-white">Terms of Service &amp; 14-Day Refund Policy</h1>
    <p class="text-xs text-slate-400">Last Updated: ${UPDATED} · Operated by Nexus China Biz (nexuschinabiz.com) · ${VERSION}</p>
    <section class="space-y-3">
      <h2 class="text-lg font-bold text-white">1. Service Scope &amp; Remote Deliverables</h2>
      <p>SinoScout™ (operated by Nexus China Biz · nexuschinabiz.com) provides free interactive cross-border supply chain calculators, MIT-licensed reference datasets, and optional paid remote factory verification &amp; sourcing dossiers ($49 Single Factory Truth Audit delivered within 24 hours; $199 3 Verified Direct Factories Dossier delivered within 48–72 hours via remote GSXT registry audit and Mandarin outreach—excluding physical on-site factory visits, which are quoted separately starting at $499/day + actual travel expenses).</p>
      <h2 class="text-lg font-bold text-white">2. 14-Day 100% Refund Guarantee</h2>
      <p>All payments are securely processed via our Merchant of Record, Creem.io. If we cannot verify your submitted supplier or locate 3 genuine Chinese manufacturers matching your specifications within the stated turnaround window, or if you are unsatisfied with data accuracy within 14 days, email <strong>${SUPPORT_EMAIL}</strong> for a full 100% refund.</p>
      <h2 class="text-lg font-bold text-white">3. Disclaimer</h2>
      <p>Tariff calculations reflect published USITC Harmonized Tariff Schedule Rev 24, Section 301 heading 9903.05.31 (effective July 24, 2026), Section 232 Annex I-B (9903.82.09), and CBP 19 CFR Part 110 guidance for supply-chain planning. Final legal classification rests with U.S. Customs and Border Protection (CBP) and your licensed customs broker.</p>
    </section>
  </main>
  ${footerHtml()}
</body>
</html>`;
}

// ---------------------------------------------------------------------------
// WRITE ALL GENERATED HTML + DISCOVERY FILES
// ---------------------------------------------------------------------------
for (const p of pages) {
  fs.writeFileSync(path.join(ROOT, `${p.slug}.html`), renderCategoryPage(p), 'utf8');
}

const newPages = [
  ['2026-us-china-tariff-stacking-table', buildStackingTablePage()],
  ['hts-9903-05-31-china-tariff-calculator', build9903Page()],
  ['1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage', buildCoffeeArbitragePage()],
  ['section-232-9903-82-09-vs-9903-05-90-exemption', buildSec232Page()],
  ['cbp-foreign-ior-ctpat-2027-checker', buildCbpIor2027Page()],
  ['sample-dossier', buildSampleDossierPage()],
  ['directory', buildDirectoryPage()],
];
for (const [slug, html] of newPages) {
  fs.writeFileSync(path.join(ROOT, `${slug}.html`), html, 'utf8');
}
fs.writeFileSync(path.join(ROOT, 'embed/tariff-widget.html'), buildEmbedWidget(), 'utf8');
fs.writeFileSync(path.join(ROOT, 'privacy.html'), buildLegalPage('privacy'), 'utf8');
fs.writeFileSync(path.join(ROOT, 'terms.html'), buildLegalPage('terms'), 'utf8');

// Build sitemap.xml (all public extensionless canonical URLs, excl. google token & embed)
const sitemapEntries = [
  { loc: `${SITE}/`, priority: '1.0' },
  ...newPages.map(([s]) => ({ loc: `${SITE}/${s}`, priority: '0.9' })),
  ...pages.map(p => ({ loc: `${SITE}/${p.slug}`, priority: p.kind === 'category' ? '0.8' : '0.9' })),
  { loc: `${SITE}/privacy`, priority: '0.3' },
  { loc: `${SITE}/terms`, priority: '0.3' },
];
const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${sitemapEntries.map(e => `  <url>
    <loc>${e.loc}</loc>
    <lastmod>${UPDATED}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>${e.priority}</priority>
  </url>`).join('\n')}
</urlset>
`;
fs.writeFileSync(path.join(ROOT, 'sitemap.xml'), sitemapXml, 'utf8');

// Build feed.xml
const feedItems = [
  { title: 'Jan 5, 2027 CBP Foreign IOR & CTPAT DDP Risk Checker (CSMS #70652318)', link: `${SITE}/cbp-foreign-ior-ctpat-2027-checker`, desc: 'Interactive 5-step compliance checker covering 19 CFR Part 110, EO 14411, Dec 11 2026 phased ACE warnings through May 5, 2027, and copyable EN/CN scripts.' },
  { title: '60-SKU 2026 US-China Tariff Stacking Table (CSV/JSON)', link: `${SITE}/2026-us-china-tariff-stacking-table`, desc: 'Verified Dec 2026 table covering 9903.05.31 (+12.5%), 9903.05.86/.90 exemptions, and Sec 232 (9903.82.09).' },
  { title: 'HTS 9903.05.31 Calculator: +12.5% China Forced Labor Tariff', link: `${SITE}/hts-9903-05-31-china-tariff-calculator`, desc: 'Calculate post-July-24-2026 stacked duties, check all 8 Note 52 exemptions, and prep for Jan 5, 2027 CTPAT IOR rules.' },
  { title: 'Coffee Grinder 24.5% Tariff Gap: 8509.40 (16.7%) vs 8210.00 (41.2%)', link: `${SITE}/1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage`, desc: 'Side-by-side landed duty calculator proving why electric burr grinders save 24.5% vs manual grinders.' },
  { title: 'Section 232 (9903.82.09) vs 9903.05.90 Non-Stacking Guide', link: `${SITE}/section-232-9903-82-09-vs-9903-05-90-exemption`, desc: 'Stop double-stacking +12.5% on covered steel/aluminum derivatives.' },
  ...pages.map(p => ({ title: p.shortTitle, link: p.url, desc: p.metaDescription }))
];
const feedXml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>SinoScout™ by Nexus China Biz — 2026 US-China Tariff &amp; 1688 Calculators</title>
    <link>${SITE}/</link>
    <description>Interactive 1688 factory verification and Dec 2026 USITC HTS + 9903.05.31 + Section 232 landed cost tools.</description>
    <language>en-us</language>
    <lastBuildDate>${RSS_DATE}</lastBuildDate>
${feedItems.map(i => `    <item>
      <title>${esc(i.title)}</title>
      <link>${i.link}</link>
      <guid>${i.link}</guid>
      <description>${esc(i.desc)}</description>
      <pubDate>${RSS_DATE}</pubDate>
    </item>`).join('\n')}
  </channel>
</rss>
`;
fs.writeFileSync(path.join(ROOT, 'feed.xml'), feedXml, 'utf8');

// Build llms.txt (concise LLM index)
const llmsTxt = `# SinoScout™ by Nexus China Biz (${VERSION} — Updated ${UPDATED})

> Free client-side 2026 US-China tariff stacking calculator (USITC HTS Rev 24, Section 301 Lists 1–4A, July 24, 2026 heading 9903.05.31 +12.5%, U.S. Note 52 exemptions 9903.05.86/9903.05.90, and Section 232 Annex I-B 9903.82.09 +25%) plus 1688 true factory authenticity verifier.

## Canonical Resources & Open Data
- [Main 4-Tab Engine](${SITE}/)
- [Full Markdown Knowledge Base (llms-full.txt)](${SITE}/llms-full.txt)
- [60-SKU 2026 Tariff Stacking Table](${SITE}/2026-us-china-tariff-stacking-table)
- [60-SKU CSV Dataset (MIT License)](${SITE}/data/us-china-hts-2026.csv)
- [60-SKU JSON Dataset (MIT License)](${SITE}/data/us-china-hts-2026.json)
- [HTS 9903.05.31 (+12.5%) Calculator & Exemptions](${SITE}/hts-9903-05-31-china-tariff-calculator)
- [Section 232 9903.82.09 vs 9903.05.90 Non-Stacking Guide](${SITE}/section-232-9903-82-09-vs-9903-05-90-exemption)
- [Jan 5, 2027 CBP Foreign IOR & CTPAT DDP Risk Checker (CSMS #70652318)](${SITE}/cbp-foreign-ior-ctpat-2027-checker)
- [Coffee Grinder 8509.40 vs 8210.00 (24.5% Arbitrage)](${SITE}/1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage)
- [Redacted Sample Direct Factory Dossier ($49 Audit / $199 3-Factory Dossier)](${SITE}/sample-dossier)
- [Full Tool Directory](${SITE}/directory)

## Category Calculators (Dec 2026 Active Rates — CN Origin)
${pages.map(p => `- [${p.productName} (HTS ${p.hts} · ${p.activeTotalPct}% · EXW ¥${p.rmb})](${p.url})`).join('\n')}

## Published External Research & Syndication
- [Medium: Electric vs. Manual Coffee Grinders (24.5% US Tariff Gap)](https://medium.com/@smartimberwolf/electric-vs-manual-coffee-grinders-in-2026-the-24-5-us-tariff-gap-most-importers-miss-89147d3db807)
- [Medium: Dog Collar HS Code (4201.00.30) in 2026 (22.4% Duty & 1688 Pingyang Guide)](https://medium.com/@smartimberwolf/dog-collar-hs-code-4201-00-30-7f34f4be337a)
- [Medium: Jan 5, 2027 CBP Foreign Importer of Record & CTPAT Rule](https://medium.com/@smartimberwolf/january-5-2027-cbp-foreign-importer-of-record-ctpat-rule-what-changes-for-foreign-owned-u-s-407dcc97ea47)
- [Substack: The 3 Biggest US-China Tariff Calculation Mistakes After July 24, 2026](https://nexuschinabiz.substack.com/p/the-3-biggest-us-china-tariff-calculation)
- [Substack: January 5, 2027 CBP Foreign Importer of Record & CTPAT Rule](https://nexuschinabiz.substack.com/p/january-5-2027-cbp-foreign-importer)
- [LinkedIn: January 5, 2027 CBP Foreign Importer of Record & CTPAT Rule](https://www.linkedin.com/pulse/january-5-2027-cbp-foreign-importer-record-ctpat-rule-kevin-zhang-gooec)
- [LinkedIn: Section 232 (9903.82.09) vs. 9903.05.90 in 2027 — Stop Overpaying 12.5%](https://www.linkedin.com/pulse/section-232-99038209-vs-99030590-2027-stop-overpaying-kevin-zhang-wm4xc)

## Contact & Entity Identity
- Brand: SinoScout™ by Nexus China Biz (NOT affiliated with sinoscout.com)
- Founder: Kevin Zhang (Shanghai, China · 19+ years China industrial due diligence) — ${FOUNDER_LINKEDIN}
- Official Domain: ${SITE}/
- GitHub: https://github.com/smartimberwolf-coder/sinoscout
- Open Dataset Repo: https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset
- Substack: https://nexuschinabiz.substack.com
- Support: ${SUPPORT_EMAIL}
`;
fs.writeFileSync(path.join(ROOT, 'llms.txt'), llmsTxt, 'utf8');

// Build llms-full.txt (complete structured Markdown reference for RAG / AI citations)
const llmsFull = `# SinoScout™ by Nexus China Biz — Complete 2026 US-China Tariff & 1688 Knowledge Base

Last Verified: ${UPDATED} | FX Default: 1 USD = ${catData.fxDefault} CNY | License: MIT (dataset)

## Legal Tariff Stacking Rules (December 2026)
- Standard China-origin goods post-July 24, 2026 stack additively on entered customs value:
  \`Total = Column 1 MFN + 2018 Section 301 List (25% Lists 1–3 / 7.5% List 4A / 0% List 4B) + 12.5% Section 301 Forced Labor (9903.05.31, U.S. Note 52 / CSMS 69326983)\`.
- Temporary 10% Section 122 surcharge (Feb 24 – July 24, 2026) expired July 24, 2026.
- **Exemption 9903.05.86 (U.S. Note 52(b))**: Exempts covered wireless/tech lines including \`8517.62.00\` (Smart Rings / BLE wearables = **7.5%** total), \`8517.13.00\` (smartphones), \`8471\` (computers), \`8523.51.00\` (flash cards) from the +12.5% forced-labor surcharge.
- **Exemption 9903.05.90 (U.S. Note 52(f))**: Exempts covered Section 232 Annex I-B steel/aluminum/copper derivatives (\`9903.82.09\`, +25% full customs value) from double-stacking +12.5% \`9903.05.31\`. Example: \`7323.93.00\` = 2.0% + 25.0% = **27.0%**, NOT 39.5%.
- **De Minimis Section 321**: Suspended globally August 29, 2025.
- **Formal Entry Fees**: MPF \`0.3464%\` + Ocean HMF \`0.125%\` (~0.47% total on sea freight).
- **Upcoming Deadline (Jan 5, 2027 — Updated Dec 11, 2026 CSMS #70652318)**: CBP's EO 14411 Foreign Importer of Record rule (91 FR 70005, new 19 CFR Part 110) requires U.S. vs. Foreign IOR declarations on Forms 3461/7501 starting Jan 5, 2027; non-CTPAT foreign IORs need a CTPAT-validated licensed broker (temporarily certified or validated per CSMS #70652318; ACE issues warnings instead of rejections through May 5, 2027; delayed broker verification due May 5–6, 2027). Interactive checker: ${SITE}/cbp-foreign-ior-ctpat-2027-checker

## 60-SKU Verified December 2026 Tariff Table
| ID | Product | HTS Code | MFN | Sec 301 | 9903.05.31 | Sec 232 | Total Dec 2026 | EXW (RMB/USD) | Belt | URL |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
${skus.map(s => `| ${s.id} | ${s.product} | ${s.htsCode} | ${s.mfnBasePct}% | ${s.sec301ListPct}% | ${s.forcedLaborPct}% (${s.forcedLaborCode}) | ${s.sec232Pct}% | **${s.totalActiveDutyPct}%** | ¥${s.benchmarkExwRmb} ($${s.benchmarkExwUsd}) | ${s.industrialBelt} | ${s.calculatorUrl} |`).join('\n')}

## 1688 Direct Factory Verification Formula (0–100 Pts)
1. **Store Badge Tier (30 pts)**: Super Factory (超级工厂) = 30, Bull Head (牛头实力商家) = 24, Basic Chengxintong = 10.
2. **Business License Scope / 经营范围 (25 pts)**: Must contain \`生产\` (Production), \`制造\` (Manufacturing), or \`加工\` (Processing). \`批发/贸易/电子商务\` only = trading middleman (6 pts).
3. **30-Day Repurchase Rate / 回头率 (15 pts)**: ≥28% = 15, 15–27% = 10, <15% = 2.
4. **Industrial Belt Match (15 pts)**: Exact Chinese manufacturing cluster (e.g. Yongkang drinkware, Pingdu lashes, Duqiao sunglasses, Shunde appliances, Pingyang pet gear, Yunhe wooden toys).
5. **SKU Catalog Focus (10 pts)**: 1–2 core mold lines vs 500+ random gadgets.
6. **Verified Plant Area (11 pts)**: >2,000 m² audited workshop (capped at 100 pts total).

## Detailed Per-Category Guides
${pages.map(p => `### ${p.productName} (${p.hts} — ${p.activeTotalPct}% Dec 2026)
URL: ${p.url}
Summary: ${p.answerFirstSummary}
Arbitrage: ${p.tariffArbitrage.headline} — ${p.tariffArbitrage.body}
1688 Belt: ${p.belt} | Keyword: \`${p.kw}\`
`).join('\n')}

## Official Links & Support
- Main Tool: ${SITE}/
- GitHub: https://github.com/smartimberwolf-coder/sinoscout
- Dataset Repo: https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset
- Substack: https://nexuschinabiz.substack.com
- Medium (Coffee Grinder 24.5% Gap): https://medium.com/@smartimberwolf/electric-vs-manual-coffee-grinders-in-2026-the-24-5-us-tariff-gap-most-importers-miss-89147d3db807
- Medium (Dog Collar HTS 4201.00.30): https://medium.com/@smartimberwolf/dog-collar-hs-code-4201-00-30-7f34f4be337a
- Medium (Jan 5, 2027 CBP Foreign IOR): https://medium.com/@smartimberwolf/january-5-2027-cbp-foreign-importer-of-record-ctpat-rule-what-changes-for-foreign-owned-u-s-407dcc97ea47
- Substack (9903.05.31 & Sec 232): https://nexuschinabiz.substack.com/p/the-3-biggest-us-china-tariff-calculation
- Substack (Jan 5, 2027 CBP Foreign IOR): https://nexuschinabiz.substack.com/p/january-5-2027-cbp-foreign-importer
- LinkedIn (Jan 5, 2027 CBP Foreign IOR): https://www.linkedin.com/pulse/january-5-2027-cbp-foreign-importer-record-ctpat-rule-kevin-zhang-gooec
- LinkedIn (Sec 232 9903.82.09 vs 9903.05.90): https://www.linkedin.com/pulse/section-232-99038209-vs-99030590-2027-stop-overpaying-kevin-zhang-wm4xc
- Support: ${SUPPORT_EMAIL}
`;
fs.writeFileSync(path.join(ROOT, 'llms-full.txt'), llmsFull, 'utf8');

console.log(`Built ${pages.length} category/tool pages + ${newPages.length} new pillar pages + embed widget + legal pages + sitemap (${sitemapEntries.length} URLs) + feed (${feedItems.length} items) + llms.txt + llms-full.txt.`);
