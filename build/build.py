#!/usr/bin/env python3
"""Builds public/index.html (English) and public/zh/index.html (Chinese) from build/data.py.

Run: python3 build/build.py
"""
import html
import re
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from data import SPOTS, SPECIES, LURES, CATCHES, T  # noqa: E402
from lures_svg import DRAW, PATH  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
VER = "13"

CATCH_META = {
    "catch-legendCatch.jpg": (848, 900, "crop-legend"),
    "catch-bass.jpg": (900, 1126, "crop-bass"),
    "catch-pike.jpg": (900, 676, "crop-pike"),
    "catch-catchGolden.jpg": (848, 900, "crop-golden"),
    "catch-barbCatch.jpg": (848, 900, "crop-barb"),
}

SP = {s[0]: s for s in SPECIES}
LU = {l[0]: l for l in LURES}
SPOT = {s[0]: s for s in SPOTS}


def sp_name(sid, k):
    s = SP[sid]
    return s[1] if k == "en" else s[2]


def lure_name(lid, k, short=False):
    l = LU[lid]
    if short:
        return l[8] if k == "en" else l[9]
    return l[4] if k == "en" else l[5]


def spot_name(sid, k):
    s = SPOT[sid]
    return s[3] if k == "en" else s[4]


def kg(w, k):
    if w < 1:
        g = f"{round(w * 1000)}\u00a0g"
        return g if k == "zh" else f"{g} ({w * 2.20462:.2f}\u00a0lb)"
    s = f"{w:.2f}\u00a0kg"
    return s if k == "zh" else f"{s} ({w * 2.20462:.2f}\u00a0lb)"


def kg_short(w):
    return f"{round(w * 1000)}\u00a0g" if w < 1 else f"{w:g}\u00a0kg"


def lure_svg(lid, cls="lure-art"):
    return f'<svg class="{cls}" viewBox="0 0 120 48" aria-hidden="true">{DRAW[lid]}</svg>'


def retrieve_svg(lid, k):
    d, dur = PATH[lid]
    surface_items = ""
    if lid == "frog":
        surface_items = "".join(f'<ellipse cx="{x}" cy="25" rx="16" ry="4" fill="#2f6b36" opacity=".9"/>' for x in (60, 120, 180, 240))
    if lid == "dropShot":
        extra = ('<path d="M160,24 V112" stroke="#9aa4a8" stroke-width="1" stroke-dasharray="3 3"/>'
                 '<rect x="154" y="106" width="12" height="7" rx="2" fill="#6c7378"/>')
    else:
        extra = ""
    rock = '<path d="M120,112 q12,-22 30,-14 q10,4 12,14z" fill="#3d4a46"/>' if lid == "crankbait" else ""
    weeds = "".join(f'<path d="M{x},112 q-6,-18 2,-30 q4,10 -2,30" fill="#2f5a3a" opacity=".8"/>' for x in (70, 210)) if lid == "softPlasticTexas" else ""
    label_surface = "surface" if k == "en" else "水面"
    label_bottom = "bottom" if k == "en" else "水底"
    return f'''<svg class="retrieve" viewBox="0 0 320 130" role="img" aria-label="{html.escape(lure_name(lid, k))}">
  <defs>
    <linearGradient id="water-{lid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#194947"/>
      <stop offset="0.55" stop-color="#0f2c2d"/>
      <stop offset="1" stop-color="#091a1c"/>
    </linearGradient>
    <radialGradient id="dotglow-{lid}">
      <stop offset="0" stop-color="#ffd27a" stop-opacity="0.7"/>
      <stop offset="1" stop-color="#ff9d4d" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="320" height="24" fill="#0b1817"/>
  <rect x="0" y="24" width="320" height="106" fill="url(#water-{lid})"/>
  <path d="M0,54 H320 M0,84 H320" stroke="#5cc8b0" stroke-width="0.6" stroke-dasharray="2 6" opacity=".2"/>
  <path d="M0,112 Q80,104 160,112 T320,110 V130 H0Z" fill="#231f1a"/>
  {rock}{weeds}{surface_items}{extra}
  <path d="M0,24 H320" stroke="#7fc8c0" stroke-width="1.3" opacity=".8"/>
  <text x="8" y="16" class="axis">{label_surface}</text><text x="8" y="125" class="axis">{label_bottom}</text>
  <path d="{d}" fill="none" stroke="#ff9d4d" stroke-width="1.8" stroke-dasharray="4 5" opacity=".82"/>
  <g>
    <circle r="11" fill="url(#dotglow-{lid})"/>
    <circle r="5" fill="#ffd27a" stroke="#ff9d4d" stroke-width="2"/>
    <animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/>
  </g>
  <path d="M296,24 L318,4" stroke="#c9d1d4" stroke-width="2" stroke-linecap="round"/>
</svg>'''


def phr(text):
    """Chinese: wrap each clause (ending in ，；。：！？) so a line breaks between clauses, not inside a phrase."""
    if not re.search(r"[\u4e00-\u9fff]", text) or "<" in text:
        return text
    parts = [x for x in re.split(r"(?<=[，；。：！？])", text) if x]
    return "".join(f'<span class="phr">{x}</span>' for x in parts)


def sec_head(label, title, sub=None):
    intro = f'<p class="sec-intro">{phr(sub)}</p>' if sub else ""
    return f'''<div class="sec-head">
          <p class="sec-eyebrow">{label}</p>
          <div class="sec-title-row"><h2>{title}</h2>{intro}</div>
        </div>'''


def tier_row(sizes, t):
    cells = "".join(f'<li class="t{i}"><b>{t["tiers"][i]}</b><span>{kg_short(w)}</span></li>' for i, w in enumerate(sizes))
    return f'<ol class="tiers">{cells}</ol>'


def page(k):
    t = T[k]
    zh = k == "zh"
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in t["nav"])

    catches = []
    for idx, (img, sid, w, cm, lid, spot, tier, badge) in enumerate(CATCHES):
        name = t["legendName"] if sid == "legend" else sp_name(sid, k)
        sub = sp_name("smallmouthBass", k) if sid == "legend" else ""
        badges = f'<span class="tag tier-{tier}">{t["tier_key"][tier]}</span>'
        if badge == "legend":
            badges = f'<span class="tag legend">♛ {t["legend"]}</span>' + badges
        if badge == "golden":
            badges = f'<span class="tag golden">✦ {t["golden"]}</span>' + badges
        cm_txt = f"{cm}\u00a0cm" if zh else f"{cm}\u00a0cm ({cm / 2.54:.1f}\u00a0in)"
        cw, ch, crop = CATCH_META.get(img, (900, 955, ""))
        feat = " catch-feature" if idx == 0 else ""
        catches.append(f'''
        <figure class="catch{feat} {crop}">
          <div class="catch-media">
            <img src="/assets/media/{img}" width="{cw}" height="{ch}" loading="lazy" decoding="async" alt="{html.escape(name)}" />
            <div class="badges">{badges}</div>
          </div>
          <figcaption>
            <h3>{html.escape(name)}{f' <small>{html.escape(sub)}</small>' if sub else ''}</h3>
            <p class="num"><span>{kg(w, k)}</span> <span class="sep" aria-hidden="true">·</span> <span>{cm_txt}</span></p>
            <p class="meta">{html.escape(lure_name(lid, k))} · {html.escape(spot_name(spot, k))}</p>
          </figcaption>
        </figure>''')

    lure_btns, lure_panels = [], []
    for i, l in enumerate(LURES):
        lid = l[0]
        eaters = [s for s in SPECIES if lid in s[5]]
        eat_txt = "、".join(sp_name(s[0], k) for s in eaters) if zh else ", ".join(sp_name(s[0], k) for s in eaters)
        depth = (t["surface"] if l[3] == "surface" else f"{l[3]} m")
        lure_btns.append(f'<button type="button" class="lure-btn" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="lp-{lid}" id="lb-{lid}" data-lure="{lid}">{lure_svg(lid)}<span>{html.escape(lure_name(lid, k, True))}</span></button>')
        lure_panels.append(f'''
        <div class="lure-panel" role="tabpanel" id="lp-{lid}" aria-labelledby="lb-{lid}"{'' if i == 0 else ' hidden'}>
          <div class="lure-head">
            <div class="lure-title">{lure_svg(lid, "lure-big")}<div><h3>{html.escape(lure_name(lid, k))}</h3></div></div>
            <ul class="specs"><li><b>{t["weight"]}</b><span>{l[2]:g} g</span></li><li><b>{t["depth"]}</b><span>{depth}</span></li><li><b>{t["unlock"]}</b><span>{l[1]}</span></li></ul>
          </div>
          <div class="retrieve-wrap">{retrieve_svg(lid, k)}</div>
          <div class="lure-notes">
            <p class="how">{phr(html.escape(l[7] if zh else l[6]))}</p>
            {f'<p class="eats"><b>{t["eats"]}</b> {html.escape(eat_txt)}</p>' if eaters else ''}
          </div>
        </div>''')

    species = []
    for s in SPECIES:
        sid = s[0]
        spots = [sp[0] for sp in SPOTS if sid in sp[2]]
        lures = "".join(f'<li>{lure_svg(x, "mini")}<span>{html.escape(lure_name(x, k, True))}</span></li>' for x in s[5])
        species.append(f'''
        <article class="fish">
          <div class="fish-media"><img src="/assets/fish/{sid}.jpg" width="520" height="303" loading="lazy" decoding="async" alt="{html.escape(sp_name(sid, k))}" /></div>
          <div class="fish-body">
            <div class="fish-head">
              <h3>{html.escape(sp_name(sid, k))}</h3>
              <p class="sci">{s[3]}</p>
            </div>
            {tier_row(s[4], t)}
            <div class="fish-meta">
              <p class="row"><b>{t["best"]}</b></p><ul class="fav">{lures}</ul>
              <p class="row where"><b>{t["where"]}</b> <span>{html.escape(("、" if zh else ", ").join(spot_name(x, k) for x in spots))}</span></p>
            </div>
          </div>
        </article>''')

    spots = []
    for sid, lvl, fish, en, zhn, note_en, note_zh in SPOTS:
        names = ("、" if zh else ", ").join(sp_name(f, k) for f in fish)
        spots.append(f'''
        <article class="spot">
          <img src="/assets/media/spot-{sid}.jpg" width="611" height="760" loading="lazy" decoding="async" alt="{html.escape(zhn if zh else en)}" />
          <span class="lv">Lv {lvl}</span>
          <div class="spot-body">
            <h3>{html.escape(zhn if zh else en)}</h3>
            <p>{phr(html.escape(note_zh if zh else note_en))}</p>
            <p class="fishes">{html.escape(names)}</p>
          </div>
        </article>''')

    play = "".join(f'<li><span class="step">{i + 1:02d}</span><h3>{a}</h3><p>{phr(b)}</p></li>' for i, (a, b) in enumerate(t["play"]))
    faq = "".join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in t["faq"])
    badges = "".join(f"<li>{b}</li>" for b in t["badges"])
    canon = "https://lunkercast.com" + t["path"]
    lang_script = '' if zh else '''<script>
    try { var pick = localStorage.getItem("lang");
      if (!pick && /^zh/i.test((navigator.languages && navigator.languages[0]) || navigator.language || "")) location.replace("/zh/" + location.hash);
    } catch (e) {}
  </script>'''

    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{t["title"]}</title>
  <meta name="description" content="{html.escape(t["desc"])}" />
  <meta name="robots" content="noindex" />
  <meta name="theme-color" content="#0b1614" />
  <link rel="canonical" href="{canon}" />
  <link rel="alternate" hreflang="en" href="https://lunkercast.com/" />
  <link rel="alternate" hreflang="zh-Hans" href="https://lunkercast.com/zh/" />
  <meta property="og:title" content="{t["title"]}" />
  <meta property="og:description" content="{html.escape(t["desc"])}" />
  <meta property="og:image" content="https://lunkercast.com/assets/media/catch-bass.jpg" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canon}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="/favicon.png" type="image/png" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  {lang_script}
  <link rel="stylesheet" href="/assets/site.css?v={VER}" />
</head>
<body class="home">
  <header class="top">
    <div class="wrap">
      <a class="brand" href="{t["path"]}"><img src="/assets/img/icon.jpg" alt="" />{t["brand"]}</a>
      <nav aria-label="{'主导航' if zh else 'Primary'}">{nav}
        <a class="lang" href="{t["other"]}" hreflang="{t["otherLang"]}" lang="{t["otherLang"]}" onclick="try{{localStorage.setItem('lang','{t["otherKey"]}')}}catch(e){{}}">{t["otherLabel"]}</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="hero-media" aria-hidden="true">
        <picture>
          <source media="(max-width: 899px) and (orientation: portrait)" srcset="/assets/media/hero-tall.jpg" />
          <img class="hero-poster" src="/assets/media/hero-wide.jpg" width="1320" height="880" alt="" fetchpriority="high" decoding="async" />
        </picture>
        <video class="hero-video" id="hero-video" muted loop playsinline preload="none" aria-hidden="true"></video>
      </div>
      <script>
      (function(){{
        var v = document.getElementById("hero-video");
        if (!v) return;
        if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {{ v.remove(); return; }}
        var wide = window.innerWidth >= 900 || window.innerWidth > window.innerHeight;
        var base = wide ? "/assets/media/hero-wide" : "/assets/media/hero-tall";
        v.poster = base + ".jpg";
        // Safari plays HEVC: same picture at about 60 % of the size.
        var hevc = v.canPlayType && v.canPlayType('video/mp4; codecs="hvc1"');
        v.src = base + (hevc ? "-hevc.mp4" : ".mp4");
        v.autoplay = true;
        v.preload = "auto";
        var p = v.play();
        if (p && p.catch) p.catch(function(){{}});
      }})();
      </script>
      <div class="hero-shade" aria-hidden="true"></div>
      <div class="wrap hero-inner">
        <div class="hero-copy">
          <p class="kicker">{t["kicker"]}</p>
          <h1>{t["h1"]}</h1>
          <p class="lede">{phr(t["lede"])}</p>
          <ul class="chips">{badges}</ul>
          <div class="cta"><a class="btn" aria-disabled="true">{t["cta"]}</a><a class="btn ghost" href="#forecast">{t["cta2"]}</a></div>
        </div>
      </div>
    </section>

    <section id="forecast" class="band band-alt forecast">
      <div class="wrap">
        {sec_head(t["f_label"], t["f_title"], t["f_sub"])}
        <div id="fc" class="fc" data-lang="{k}">
          <div class="fc-spots" role="tablist" aria-label="{t["f_title"]}"></div>
          <div class="fc-main"><noscript>{'需要开启 JavaScript 才能看到实时鱼情。' if zh else 'Turn on JavaScript to see the live bite.'}</noscript></div>
        </div>
      </div>
    </section>

    <section id="wall" class="band band-base wall">
      <div class="wrap">
        {sec_head(t["wall_label"], t["wall_title"], t["wall_sub"])}
        <div class="catch-grid">{"".join(catches)}</div>
      </div>
    </section>

    <section id="lures" class="band band-alt lures">
      <div class="wrap">
        {sec_head(t["lure_label"], t["lure_title"], t["lure_sub"])}
        <div class="tacklebox">
          <div class="lure-grid" role="tablist" aria-label="{t["lure_title"]}">{"".join(lure_btns)}</div>
          <div class="lure-stage">{"".join(lure_panels)}</div>
        </div>
      </div>
    </section>

    <section id="species" class="band band-base species">
      <div class="wrap">
        {sec_head(t["species_label"], t["species_title"], t["species_sub"])}
        <div class="fish-grid">{"".join(species)}</div>
      </div>
    </section>

    <section id="spots" class="band band-alt spots-band">
      <div class="wrap">
        {sec_head(t["spots_label"], t["spots_title"], t["spots_sub"])}
        <div class="spot-grid">{"".join(spots)}</div>
      </div>
    </section>

    <section id="play" class="band band-base play-band">
      <div class="wrap">
        {sec_head(t["play_label"], t["play_title"], t["play_sub"])}
        <div class="play-layout">
          <div class="play-main">
            <ol class="play">{play}</ol>
            <div class="challenge-promo">
              <h3>{t["ch_title"]}</h3>
              <p>{phr(t["ch_text"])}</p>
            </div>
          </div>
          <div class="play-media">
            <video class="fight-video" data-src="/assets/media/fight.mp4" poster="/assets/media/fight-poster.jpg" width="720" height="900" muted loop playsinline preload="none" aria-hidden="true"></video>
          </div>
        </div>
      </div>
    </section>

    <section id="support" class="band band-alt support-band">
      <div class="wrap support-layout">
        {sec_head(t["help_label"], t["help_title"], t["help_sub"])}
        <div class="faq">{faq}</div>
      </div>
    </section>
  </main>

  <footer class="foot">
    <div class="wrap">
      <span>© 2026 {t["brand"]}</span>
      <a href="{'/zh/privacy/' if zh else '/privacy/'}">{t["privacy"]}</a>
      <a href="#support">{t["help_title"]}</a>
      <a href="https://sdkpod.com/{'zh' if zh else 'en'}/" target="_blank" rel="noopener">{t["made"]}</a>
    </div>
  </footer>
  <script src="/assets/forecast.js?v={VER}" defer></script>
  <script src="/assets/app.js?v={VER}" defer></script>
</body>
</html>
'''


def main():
    for k, rel in (("en", "index.html"), ("zh", "zh/index.html")):
        path = os.path.join(ROOT, rel)
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(k))
        print("wrote", os.path.normpath(path))


if __name__ == "__main__":
    main()
