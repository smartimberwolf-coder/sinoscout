# SinoScout™ by Nexus China Biz — 2026 US-China Tariff Engine & 1688 Factory Verifier

**Official Live Web App (Free, Zero Login):** https://www.nexuschinabiz.com/

SinoScout™ is a zero-login cross-border supply chain tool built for Amazon FBA, TikTok Shop US, Etsy, and Shopify importers. Filter out Chinese trading middlemen on 1688.com in 10 seconds and calculate **December 2026** US landed costs across Column 1 MFN, 2018 Section 301 Lists, **July 24, 2026 heading `9903.05.31` (+12.5%)**, **`9903.05.86` / `9903.05.90` exemptions**, and **Section 232 Annex I-B (`9903.82.09`, +25%)**.

## Key Tools & Open Data
- **Main 4-Tab Interactive Engine:** https://www.nexuschinabiz.com/
- **60-SKU 2026 US-China Tariff Stacking Table (CSV/JSON):** https://www.nexuschinabiz.com/2026-us-china-tariff-stacking-table
- **HTS `9903.05.31` (+12.5%) Calculator & Note 52 Exemptions:** https://www.nexuschinabiz.com/hts-9903-05-31-china-tariff-calculator
- **Section 232 (`9903.82.09`) vs `9903.05.90` Non-Stacking Guide:** https://www.nexuschinabiz.com/section-232-9903-82-09-vs-9903-05-90-exemption
- **Coffee Grinder 24.5% Tariff Arbitrage (`8509.40` vs `8210.00`):** https://www.nexuschinabiz.com/1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage
- **1688 True Factory Authenticity Scorer (0–100 pts):** https://www.nexuschinabiz.com/1688-factory-verification-guide
- **1688 to Amazon FBA & TikTok Shop Calculator:** https://www.nexuschinabiz.com/1688-to-amazon-fba-calculator
- **Redacted Sample Pro Sourcing Dossier:** https://www.nexuschinabiz.com/sample-dossier
- **Full Tool Directory (36+ Pages):** https://www.nexuschinabiz.com/directory
- **AI / LLM Knowledge Base:** https://www.nexuschinabiz.com/llms.txt · https://www.nexuschinabiz.com/llms-full.txt

## Notable Verified December 2026 Rates (CN Origin)
| Product | HTS Code | Key Chapter 99 Rule | Dec 2026 Duty |
| :--- | :--- | :--- | :--- |
| Smart Ring / BLE Wearable | `8517.62.00` | `9903.05.86` Exempt from +12.5% | **7.5%** |
| Electric Coffee Grinder | `8509.40.00` | List 4B (0%) + `9903.05.31` (+12.5%) | **16.7%** |
| Manual Coffee Grinder | `8210.00.00` | List 3 (25%) + `9903.05.31` (+12.5%) | **41.2%** |
| Polarized Sunglasses | `9004.10.00` | List 4A (7.5%) + `9903.05.31` (+12.5%) | **22.0%** |
| Dog Collar & Harness | `4201.00.30` | List 4A (7.5%) + `9903.05.31` (+12.5%) | **22.4%** |
| 304 Stainless Tumbler | `7323.93.00` | Sec 232 `9903.82.09` (+25%) + `9903.05.90` | **27.0%** |
| Travel Backpack | `4202.92.31` | List 4A (7.5%) + `9903.05.31` (+12.5%) | **37.6%** |
| Synthetic Yoga Leggings | `6104.63.20` | List 4A (7.5%) + `9903.05.31` (+12.5%) | **48.2%** |

## Companion Open-Source Dataset & CLI
See [`us-china-2026-hts-tariff-dataset`](https://github.com/smartimberwolf-coder/us-china-2026-hts-tariff-dataset) (MIT license) for the standalone JSON/CSV dataset and zero-dependency Node CLI.

## Embed the Calculator Free
```html
<iframe src="https://www.nexuschinabiz.com/embed/tariff-widget" width="100%" height="520" style="border:1px solid #1e293b;border-radius:12px;" loading="lazy" title="SinoScout 2026 US-China Tariff Calculator"></iframe>
```

## Rebuild & Push IndexNow
```bash
python3 scripts/generate_data.py
node scripts/build.mjs
npx -y tailwindcss@3.4.17 -c scripts/tailwind.config.js -i scripts/input.css -o assets/styles.css --minify
node scripts/ping-indexnow.mjs
```

---
Operated by **Nexus China Biz** · Support: `smartimberwolf@gmail.com` · Website: https://www.nexuschinabiz.com/
