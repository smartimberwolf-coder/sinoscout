#!/usr/bin/env node
/**
 * Submits every canonical URL in sitemap.xml to IndexNow (Bing, ChatGPT Search, Copilot, DuckDuckGo).
 * Run right after deploying to https://www.nexuschinabiz.com/:
 *   node scripts/ping-indexnow.mjs
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const HOST = 'www.nexuschinabiz.com';
const KEY = 'e8b4f2a9c7d14036b5e2a8f9c1d4e702';

const xml = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
const urlList = [...xml.matchAll(/<loc>(.*?)<\/loc>/g)].map(m => m[1].trim());

console.log(`Submitting ${urlList.length} URLs to IndexNow for ${HOST}...`);
const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({
    host: HOST,
    key: KEY,
    keyLocation: `https://${HOST}/${KEY}.txt`,
    urlList
  })
});
console.log(`IndexNow HTTP ${res.status} ${res.statusText}`);
if (!res.ok && res.status !== 202) {
  console.error(await res.text());
  process.exit(1);
}
console.log('Done! Bing/Copilot/ChatGPT Search will recrawl shortly.');
