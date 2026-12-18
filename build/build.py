#!/usr/bin/env python3
"""Builds public/index.html (English) and public/zh/index.html (Chinese) from build/data.py.

Run: python3 build/build.py
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from data import SPOTS, SPECIES, LURES, CATCHES, T  # noqa: E402
from lures_svg import DRAW, PATH  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
VER = "8"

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
        g = f"{round(w * 1000)} g"
        return g if k == "zh" else f"{g} ({w * 2.20462:.2f} lb)"
    s = f"{w:.2f} kg"
    return s if k == "zh" else f"{s} ({w * 2.20462:.2f} lb)"


def kg_short(w):
    return f"{round(w * 1000)} g" if w < 1 else f"{w:g} kg"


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
  <defs><linearGradient id="water-{lid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b4a4a"/><stop offset="1" stop-color="#0c2224"/></linearGradient></defs>
  <rect x="0" y="24" width="320" height="106" fill="url(#water-{lid})"/>
  <path d="M0,112 Q80,104 160,112 T320,110 V130 H0Z" fill="#2a2620"/>
  {rock}{weeds}{surface_items}{extra}
  <path d="M0,24 H320" stroke="#7fc8c0" stroke-width="1.2" opacity=".7"/>
  <text x="6" y="18" class="axis">{label_surface}</text><text x="6" y="126" class="axis">{label_bottom}</text>
  <path d="{d}" fill="none" stroke="#ff9d4d" stroke-width="1.6" stroke-dasharray="4 5" opacity=".75"/>
  <circle r="5.5" fill="#ffd27a" stroke="#ff9d4d" stroke-width="2">
    <animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/>
  </circle>
  <path d="M296,24 L318,4" stroke="#c9d1d4" stroke-width="2"/>
</svg>'''


def tier_row(sizes, t):
    cells = "".join(f'<li class="t{i}"><b>{t["tiers"][i]}</b><span>{kg_short(w)}</span></li>' for i, w in enumerate(sizes))
    return f'<ol class="tiers">{cells}</ol>'


def page(k):
    t = T[k]
    zh = k == "zh"
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in t["nav"])

    catches = []
    for img, sid, w, cm, lid, spot, tier, badge in CATCHES:
        name = t["legendName"] if sid == "legend" else sp_name(sid, k)
        sub = sp_name("smallmouthBass", k) if sid == "legend" else ""
        badges = f'<span class="tag tier-{tier}">{t["tier_key"][tier]}</span>'
        if badge == "legend":
            badges = f'<span class="tag legend">♛ {t["legend"]}</span>' + badges
        if badge == "golden":
            badges = f'<span class="tag golden">✦ {t["golden"]}</span>' + badges
        cm_txt = f"{cm} cm" if zh else f"{cm} cm ({cm / 2.54:.1f} in)"
        catches.append(f'''
        <figure class="catch">
          <img src="/assets/media/{img}" width="900" height="955" loading="lazy" alt="{html.escape(name)}" />
          <figcaption>
            <div class="badges">{badges}</div>
            <h3>{html.escape(name)}{f' <small>{html.escape(sub)}</small>' if sub else ''}</h3>
            <p class="num">{kg(w, k)} · {cm_txt}</p>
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
          <div class="lure-head">{lure_svg(lid, "lure-big")}<div><h3>{html.escape(lure_name(lid, k))}</h3>
            <ul class="specs"><li><b>{t["weight"]}</b>{l[2]:g} g</li><li><b>{t["depth"]}</b>{depth}</li><li><b>{t["unlock"]}</b>{l[1]}</li></ul></div></div>
          {retrieve_svg(lid, k)}
          <p class="how">{html.escape(l[7] if zh else l[6])}</p>
          {f'<p class="eats"><b>{t["eats"]}</b> {html.escape(eat_txt)}</p>' if eaters else ''}
        </div>''')

    species = []
    for s in SPECIES:
        sid = s[0]
        spots = [sp[0] for sp in SPOTS if sid in sp[2]]
        lures = "".join(f'<li>{lure_svg(x, "mini")}<span>{html.escape(lure_name(x, k, True))}</span></li>' for x in s[5])
        species.append(f'''
        <article class="fish">
          <img src="/assets/fish/{sid}.jpg" width="520" height="303" loading="lazy" alt="{html.escape(sp_name(sid, k))}" />
          <div class="fish-body">
            <h3>{html.escape(sp_name(sid, k))}</h3>
            <p class="sci">{s[3]}</p>
            {tier_row(s[4], t)}
            <p class="row"><b>{t["best"]}</b></p><ul class="fav">{lures}</ul>
            <p class="row"><b>{t["where"]}</b> {html.escape(("、" if zh else ", ").join(spot_name(x, k) for x in spots))}</p>
          </div>
        </article>''')

    spots = []
    for sid, lvl, fish, en, zhn, note_en, note_zh in SPOTS:
        names = ("、" if zh else ", ").join(sp_name(f, k) for f in fish)
        spots.append(f'''
        <article class="spot">
          <img src="/assets/media/spot-{sid}.jpg" width="760" height="945" loading="lazy" alt="{html.escape(zhn if zh else en)}" />
          <div class="spot-body"><span class="lv">Lv {lvl}</span>
            <h3>{html.escape(zhn if zh else en)}</h3>
            <p>{html.escape(note_zh if zh else note_en)}</p>
            <p class="fishes">{html.escape(names)}</p></div>
        </article>''')

    play = "".join(f'<li><span class="step">{i + 1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t["play"]))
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
      <video class="hero-video" src="/assets/media/fight.mp4" poster="/assets/media/fight-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video>
      <div class="hero-shade"></div>
      <div class="wrap hero-inner">
        <p class="kicker">{t["kicker"]}</p>
        <h1>{t["h1"]}</h1>
        <p class="lede">{t["lede"]}</p>
        <ul class="chips">{badges}</ul>
        <div class="cta"><a class="btn" aria-disabled="true">{t["cta"]}</a><a class="btn ghost" href="#forecast">{t["cta2"]}</a></div>
      </div>
    </section>

    <section id="forecast" class="block forecast">
      <div class="wrap">
        <div class="sec-head"><h2>{t["f_title"]}</h2><p>{t["f_sub"]}</p></div>
        <div id="fc" class="fc" data-lang="{k}">
          <div class="fc-spots" role="tablist" aria-label="{t["f_title"]}"></div>
          <div class="fc-main"><noscript>{'需要开启 JavaScript 才能看到实时鱼情。' if zh else 'Turn on JavaScript to see the live bite.'}</noscript></div>
        </div>
      </div>
    </section>

    <section id="wall" class="block">
      <div class="wrap sec-head"><h2>{t["wall_title"]}</h2><p>{t["wall_sub"]}</p></div>
      <div class="rail catches">{"".join(catches)}</div>
    </section>

    <section id="lures" class="block">
      <div class="wrap">
        <div class="sec-head"><h2>{t["lure_title"]}</h2><p>{t["lure_sub"]}</p></div>
        <div class="tacklebox">
          <div class="lure-grid" role="tablist" aria-label="{t["lure_title"]}">{"".join(lure_btns)}</div>
          <div class="lure-stage">{"".join(lure_panels)}</div>
        </div>
      </div>
    </section>

    <section id="species" class="block">
      <div class="wrap">
        <div class="sec-head"><h2>{t["species_title"]}</h2><p>{t["species_sub"]}</p></div>
        <div class="fish-grid">{"".join(species)}</div>
      </div>
    </section>

    <section id="spots" class="block">
      <div class="wrap sec-head"><h2>{t["spots_title"]}</h2><p>{t["spots_sub"]}</p></div>
      <div class="rail spots">{"".join(spots)}</div>
    </section>

    <section id="play" class="block">
      <div class="wrap">
        <div class="sec-head"><h2>{t["play_title"]}</h2></div>
        <ol class="play">{play}</ol>
        <div class="challenge-promo"><h3>{t["ch_title"]}</h3><p>{t["ch_text"]}</p></div>
      </div>
    </section>

    <section id="support" class="block">
      <div class="wrap">
        <div class="sec-head"><h2>{t["help_title"]}</h2></div>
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
