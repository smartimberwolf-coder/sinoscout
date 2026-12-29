#!/usr/bin/env python3
"""
Strict 10-point verification suite for SinoScout™ V4.0.
Exits non-zero on ANY failure.
"""
import glob
import json
import os
import re
import subprocess
import tempfile
import html as html_lib
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

def check(cond, msg):
    if not cond:
        errors.append(msg)
        print(f"FAIL: {msg}")
    else:
        print(f"PASS: {msg}")

# 1. google0f1b078fd0c234dc.html untouched
gdiff = subprocess.check_output(["git", "-C", ROOT, "diff", "google0f1b078fd0c234dc.html"]).decode().strip()
gexists = os.path.exists(os.path.join(ROOT, "google0f1b078fd0c234dc.html"))
check(gexists and gdiff == "", "google0f1b078fd0c234dc.html exists and git diff is empty")

# Gather HTML files
root_htmls = sorted(glob.glob(os.path.join(ROOT, "*.html")))
embed_htmls = sorted(glob.glob(os.path.join(ROOT, "embed", "*.html")))
all_htmls = root_htmls + embed_htmls

# 2. Zero cdn.tailwindcss.com across all HTML
cdn_hits = [os.path.relpath(f, ROOT) for f in all_htmls if "cdn.tailwindcss.com" in open(f, encoding="utf-8").read()]
check(len(cdn_hits) == 0, f"Zero cdn.tailwindcss.com across {len(all_htmls)} HTML files (hits={cdn_hits})")

# 3. Zero sinoscout.vercel.app outside vercel.json
check_files = all_htmls + [os.path.join(ROOT, x) for x in ["README.md", "sitemap.xml", "feed.xml", "llms.txt", "llms-full.txt"]]
mirror_hits = [os.path.relpath(f, ROOT) for f in check_files if "sinoscout.vercel.app" in open(f, encoding="utf-8").read()]
check(len(mirror_hits) == 0, f"Zero sinoscout.vercel.app outside vercel.json (hits={mirror_hits})")

# 4. Zero V3.2 / V3.5 anywhere in public files
old_ver_hits = []
for f in check_files:
    c = open(f, encoding="utf-8").read()
    if re.search(r"\bV3\.[0-9]+\b", c):
        old_ver_hits.append(os.path.relpath(f, ROOT))
check(len(old_ver_hits) == 0, f"Zero legacy V3.x strings (hits={old_ver_hits})")

# 5. Head/SEO/branding checks on every public HTML file
bad_meta = []
bad_ld = []
bad_faq_parity = []
bad_js = []
cat_texts = {}
cat_words = {}

cat_data = json.load(open(os.path.join(ROOT, "data/categories.json"), encoding="utf-8"))
cat_slugs = {p["slug"] for p in cat_data["pages"] if p["kind"] == "category"}

for f in all_htmls:
    rel = os.path.relpath(f, ROOT)
    base = os.path.basename(f)
    if base == "google0f1b078fd0c234dc.html":
        continue
    raw = open(f, encoding="utf-8").read()
    is_embed = rel.startswith("embed/")
    is_legal = base in ("privacy.html", "terms.html")

    title_m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S)
    title = html_lib.unescape(title_m.group(1)).strip() if title_m else ""
    if not title or len(title) > 65:
        bad_meta.append(f"{rel}: title len={len(title)} ({title!r})")

    if not is_embed:
        canon_m = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', raw)
        canon = canon_m.group(1) if canon_m else ""
        if not canon.startswith("https://www.nexuschinabiz.com/") or canon.endswith(".html"):
            bad_meta.append(f"{rel}: bad canonical={canon!r}")
        if 'href="/favicon.ico"' not in raw:
            bad_meta.append(f"{rel}: missing favicon.ico")
        if "https://www.nexuschinabiz.com/og-cover.png" not in raw:
            bad_meta.append(f"{rel}: missing og-cover.png")
        if "kevin@nexuschinabiz.com" not in raw:
            bad_meta.append(f"{rel}: missing support email kevin@nexuschinabiz.com")
        if not is_legal and ("https://www.creem.io/product/prod_1tyRYQGhwdA6VrgZtfXJ8Q" not in raw or "https://www.creem.io/product/prod_7hPzBGiMJaNrqLYlIYyfh8" not in raw):
            bad_meta.append(f"{rel}: missing Creem $49/$199 product links")

    # 6. JSON-LD validation + FAQ visible parity
    body_m = re.search(r"<body[^>]*>(.*)</body>", raw, re.S)
    body_html = body_m.group(1) if body_m else ""
    body_no_script = re.sub(r"<script.*?</script>", " ", body_html, flags=re.S | re.I)
    body_no_style = re.sub(r"<style.*?</style>", " ", body_no_script, flags=re.S | re.I)
    visible_text = html_lib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_no_style))).strip()

    for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S):
        try:
            obj = json.loads(block)
            items = obj.get("@graph", [obj]) if isinstance(obj, dict) else []
            for it in items:
                if isinstance(it, dict) and it.get("@type") == "FAQPage":
                    for qobj in it.get("mainEntity", []):
                        q = html_lib.unescape(qobj.get("name", "")).strip()
                        if q not in visible_text:
                            bad_faq_parity.append(f"{rel}: missing visible FAQ {q!r}")
        except Exception as e:
            bad_ld.append(f"{rel}: JSON-LD parse error {e}")

    # 7. Inline JS syntax check via node --check
    for idx, js in enumerate(re.findall(r"<script>(.*?)</script>", raw, re.S)):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(js)
            tp = tf.name
        try:
            proc = subprocess.run(["node", "--check", tp], capture_output=True, text=True)
            if proc.returncode != 0:
                bad_js.append(f"{rel}#script{idx}: {proc.stderr.strip()[:200]}")
        finally:
            os.unlink(tp)

    # 8. Collect visible main content for similarity + word count on category pages
    slug = base[:-5]
    if not is_embed and slug in cat_slugs:
        main_m = re.search(r"<main[^>]*>(.*)</main>", raw, re.S)
        main_html = main_m.group(1) if main_m else body_html
        main_ns = re.sub(r"<script.*?</script>", " ", main_html, flags=re.S | re.I)
        main_txt = html_lib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", main_ns))).strip()
        cat_texts[slug] = main_txt
        cat_words[slug] = len(main_txt.split())

check(len(bad_meta) == 0, f"Meta/canonical/icon/OG/email/Creem valid on all pages (issues={bad_meta[:5]})")
check(len(bad_ld) == 0, f"All JSON-LD blocks valid (issues={bad_ld})")
check(len(bad_faq_parity) == 0, f"100% visible FAQ <-> FAQPage JSON-LD parity (issues={bad_faq_parity[:5]})")
check(len(bad_js) == 0, f"All inline JS scripts pass node --check (issues={bad_js})")

# Word counts & pairwise similarity across 27 category pages
min_words = min(cat_words.values())
avg_words = sum(cat_words.values()) / len(cat_words)
low_word_pages = [(k, v) for k, v in cat_words.items() if v < 750]
print(f"INFO: Category main-content words: min={min_words}, avg={avg_words:.1f}, count={len(cat_words)}")
check(len(low_word_pages) == 0, f"All {len(cat_words)} category pages have >= 750 visible main-content words (low={low_word_pages})")

slugs_list = sorted(cat_texts.keys())
sims = []
# Sample all pairs (27*26/2 = 351 pairs — super fast!)
for i in range(len(slugs_list)):
    for j in range(i + 1, len(slugs_list)):
        s1, s2 = cat_texts[slugs_list[i]], cat_texts[slugs_list[j]]
        sims.append((SequenceMatcher(None, s1, s2).ratio(), slugs_list[i], slugs_list[j]))
avg_sim = sum(x[0] for x in sims) / len(sims)
max_sim = max(sims, key=lambda x: x[0])
print(f"INFO: Pairwise visible-text similarity across {len(sims)} pairs: avg={avg_sim:.1%}, max={max_sim[0]:.1%} ({max_sim[1]} vs {max_sim[2]})")
check(avg_sim < 0.45, f"Average pairwise category similarity < 45% (actual={avg_sim:.1%})")

# 9. assets/styles.css check
css_path = os.path.join(ROOT, "assets/styles.css")
css_ok = os.path.exists(css_path) and os.path.getsize(css_path) > 5000
css_txt = open(css_path, encoding="utf-8").read() if css_ok else ""
check(css_ok and "bg-slate-950" in css_txt and "text-teal-400" in css_txt, f"assets/styles.css exists ({os.path.getsize(css_path) if css_ok else 0} bytes) with expected classes")
check(not os.path.exists(os.path.join(ROOT, "package.json")), "No root package.json present")

# 10. sitemap.xml & vercel.json integrity
vj = json.load(open(os.path.join(ROOT, "vercel.json"), encoding="utf-8"))
check(vj.get("cleanUrls") is True and vj.get("trailingSlash") is False, "vercel.json preserves cleanUrls:true & trailingSlash:false")
check(any(r.get("has", [{}])[0].get("value") == "sinoscout.vercel.app" for r in vj.get("redirects", [])), "vercel.json includes sinoscout.vercel.app permanent redirect")

sxml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sxml)
missing_locs = []
for loc in locs:
    if not loc.startswith("https://www.nexuschinabiz.com/"):
        missing_locs.append(loc)
        continue
    rel = loc[len("https://www.nexuschinabiz.com/"):]
    target = "index.html" if rel == "" else f"{rel}.html"
    if not os.path.exists(os.path.join(ROOT, target)):
        missing_locs.append(f"{loc} -> {target}")
check(len(missing_locs) == 0, f"All {len(locs)} sitemap URLs resolve to existing HTML files (missing={missing_locs})")

# Assets exist
for a in ["favicon.svg", "favicon.ico", "apple-touch-icon.png", "logo-512.png", "og-cover.png", "e8b4f2a9c7d14036b5e2a8f9c1d4e702.txt"]:
    check(os.path.exists(os.path.join(ROOT, a)) and os.path.getsize(os.path.join(ROOT, a)) > 10, f"Asset {a} exists and non-empty")

if errors:
    print(f"\nSUMMARY: FAILED ({len(errors)} error(s))")
    raise SystemExit(1)
print("\nSUMMARY: ALL CHECKS PASSED (0 errors)!")
