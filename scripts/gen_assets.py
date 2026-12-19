#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

def draw_logo_mark(size):
    """Draw a crisp rounded-square dark navy emblem with teal/emerald shield + compass + SS."""
    scale = 4
    s = size * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Rounded dark navy background
    pad = int(s * 0.04)
    radius = int(s * 0.22)
    d.rounded_rectangle([pad, pad, s - pad, s - pad], radius=radius, fill=(11, 17, 32, 255), outline=(20, 184, 166, 255), width=max(2, int(s * 0.03)))

    # Outer teal shield
    cx = s / 2
    cy = s / 2
    shield_outer = [
        (cx, s * 0.14),
        (s * 0.80, s * 0.26),
        (s * 0.76, s * 0.60),
        (cx, s * 0.88),
        (s * 0.24, s * 0.60),
        (s * 0.20, s * 0.26),
    ]
    d.polygon(shield_outer, fill=(15, 23, 42, 255), outline=(45, 212, 191, 255))
    # Thicker shield border
    w = max(2, int(s * 0.035))
    for i in range(len(shield_outer)):
        p1 = shield_outer[i]
        p2 = shield_outer[(i + 1) % len(shield_outer)]
        d.line([p1, p2], fill=(45, 212, 191, 255), width=w)

    # Subtle compass diamond behind text
    comp_top = (cx, s * 0.21)
    comp_right = (s * 0.72, s * 0.48)
    comp_bot = (cx, s * 0.79)
    comp_left = (s * 0.28, s * 0.48)
    d.polygon([comp_top, comp_right, comp_bot, comp_left], fill=(16, 185, 129, 38), outline=(16, 185, 129, 110))

    # Diagonal compass needle accents
    d.line([(cx, s * 0.21), (cx, s * 0.31)], fill=(52, 211, 153, 255), width=max(2, int(s * 0.025)))
    d.line([(cx, s * 0.69), (cx, s * 0.79)], fill=(52, 211, 153, 255), width=max(2, int(s * 0.025)))

    # Crisp SS monogram
    font = load_font(int(s * 0.30), bold=True)
    text = "SS"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (s - tw) / 2 - bbox[0]
    ty = (s - th) / 2 - bbox[1] - s * 0.015
    d.text((tx, ty), text, font=font, fill=(248, 250, 252, 255))

    return img.resize((size, size), Image.Resampling.LANCZOS)

# 1. favicon.svg
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img" aria-label="SinoScout">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#14b8a6"/>
      <stop offset="100%" stop-color="#10b981"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="120" height="120" rx="28" fill="#0b1120" stroke="url(#g)" stroke-width="5"/>
  <path d="M64 18 L102 34 L97 76 L64 110 L31 76 L26 34 Z" fill="#0f172a" stroke="url(#g)" stroke-width="5" stroke-linejoin="round"/>
  <polygon points="64,26 88,61 64,98 40,61" fill="#10b981" fill-opacity="0.16" stroke="#34d399" stroke-width="1.5"/>
  <text x="64" y="75" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="38" fill="#f8fafc" letter-spacing="-1">SS</text>
</svg>
'''
with open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8") as f:
    f.write(svg)

# 2. logo-512.png, apple-touch-icon.png, favicon.ico
logo512 = draw_logo_mark(512)
logo512.save(os.path.join(ROOT, "logo-512.png"), "PNG")

apple = logo512.resize((180, 180), Image.Resampling.LANCZOS)
apple.save(os.path.join(ROOT, "apple-touch-icon.png"), "PNG")

logo512.save(os.path.join(ROOT, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])

# 3. og-cover.png (1200x630)
W, H = 1200, 630
og = Image.new("RGB", (W, H), (11, 17, 32))
draw = ImageDraw.Draw(og, "RGBA")

# Subtle gradient background bands
for y in range(H):
    t = y / H
    r = int(11 + t * 5)
    g = int(17 + t * 14)
    b = int(32 + t * 22)
    draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

# Ambient radial-style glow shapes
draw.ellipse([760, -140, 1340, 440], fill=(20, 184, 166, 36))
draw.ellipse([-120, 360, 420, 820], fill=(16, 185, 129, 28))

# Subtle grid lines
for x in range(0, W, 60):
    draw.line([(x, 0), (x, H)], fill=(148, 163, 184, 14), width=1)
for y in range(0, H, 60):
    draw.line([(0, y), (W, y)], fill=(148, 163, 184, 14), width=1)

# Outer card frame
draw.rounded_rectangle([36, 36, W - 36, H - 36], radius=28, outline=(45, 212, 191, 90), width=2)

# Paste emblem top-left
emblem = draw_logo_mark(92)
og.paste(emblem, (82, 82), emblem)

# Fonts
f_brand = load_font(30, bold=True)
f_tag = load_font(22, bold=True)
f_h1 = load_font(54, bold=True)
f_sub = load_font(27, bold=False)
f_badge = load_font(22, bold=True)
f_foot = load_font(22, bold=False)

# Brand header
draw.text((196, 92), "SinoScout™ by Nexus China Biz", font=f_brand, fill=(248, 250, 252, 255))
draw.text((196, 132), "DEC 2026 EDITION · V4.0 · USITC CHAPTER 99 VERIFIED", font=f_tag, fill=(45, 212, 191, 255))

# Main headline
draw.text((82, 226), "2026 US-China Tariff Engine", font=f_h1, fill=(255, 255, 255, 255))
draw.text((82, 294), "& 1688 True Factory Verifier", font=f_h1, fill=(52, 211, 153, 255))

# Subheadline
draw.text((82, 378), "Real 9903.05.31 (+12.5%), Sec. 232 (9903.82.09) & 9903.05.86 / .90 exemptions", font=f_sub, fill=(203, 213, 225, 255))
draw.text((82, 416), "Compare Pre- vs. Post-July 24, 2026 landed costs & vet 1688 factories in seconds.", font=f_sub, fill=(148, 163, 184, 255))

# Badges row
badges = [
    ("60+ HTS SKUs", (13, 148, 136, 55), (94, 234, 212, 255)),
    ("Free Interactive Calculator", (16, 185, 129, 55), (110, 231, 183, 255)),
    ("Zero-Login · Open Dataset", (59, 130, 246, 55), (147, 197, 253, 255)),
]
bx = 82
by = 486
for label, bg, fg in badges:
    bb = draw.textbbox((0, 0), label, font=f_badge)
    bw = (bb[2] - bb[0]) + 44
    draw.rounded_rectangle([bx, by, bx + bw, by + 50], radius=12, fill=bg, outline=fg[:3] + (140,), width=2)
    draw.text((bx + 22, by + 11), label, font=f_badge, fill=fg)
    bx += bw + 18

# Footer domain pill
draw.text((82, 558), "nexuschinabiz.com", font=f_brand, fill=(226, 232, 240, 255))
draw.text((865, 563), "USITC · CSMS 69326983", font=f_foot, fill=(148, 163, 184, 255))

og.save(os.path.join(ROOT, "og-cover.png"), "PNG", optimize=True)

for name in ["favicon.svg", "favicon.ico", "apple-touch-icon.png", "logo-512.png", "og-cover.png"]:
    p = os.path.join(ROOT, name)
    print(f"Generated {name}: {os.path.getsize(p)} bytes")
