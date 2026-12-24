#!/usr/bin/env python3
"""Builds every page of lunkercast.com in English (/) and Simplified Chinese (/zh/) from build/data.py.

Each page has its own URL, title, description, canonical link and language alternates, so search engines can list
them one by one. Run: python3 build/build.py
"""
import html
import json
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from data import GAME, REGIONS, SPOT_TEXT, SPOTS, SPECIES, LURES, CATCHES, T, FISH_DESC, COMFORT, SLUG_FISH, SLUG_LURE, SLUG_SPOT  # noqa: E402
from lures_svg import DRAW, PATH  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
SITE = "https://lunkercast.com"
VER = "29"
# Flip to True at App Store launch: drops the noindex tag from every page. The sitemap is ready either way.
INDEXABLE = False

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

# Words for the new pages (the section texts themselves live in data.T).
U = {
    "en": {
        "home": "Home", "bite": "Today’s bite", "lures": "Lures", "fish": "Fish", "waters": "Waters", "help": "Help",
        "nav": [("bite", "Bite"), ("lures", "Lures"), ("fish", "Fish"), ("waters", "Waters"), ("help", "Help")],
        "more": "More", "allLures": "All lures", "allFish": "All fish", "allWaters": "All waters", "fullBite": "Full forecast →",
        "explore": "Explore", "exploreLures": "Nine lures and how each one swims.", "exploreFish": "Fifty-two species, their sizes and habits.",
        "exploreWaters": "Fifty waters, from a lotus pond in China to the open ocean.",
        "lureHow": "How to fish it", "lureEats": "Fish that go for it", "lureSpecs": "Specs", "unlockAt": "Unlocks at level",
        "fishAbout": "About this fish", "fishSizes": "Medal weights", "fishLures": "Best lures", "fishWhere": "Where to find it",
        "fishTemp": "Likes water at", "sameWater": "Also in these waters",
        "waterFish": "Fish here", "waterBite": "The bite here right now", "waterLures": "Lures that work here",
        "biteHow": "How the forecast works",
        "biteText": [
            ("Feeding spells", "Fish feed in spells. Every six minutes each water turns slow, steady or hot, blending over ninety seconds; about a quarter of spells are hot. The bars show the next hour."),
            ("Weather and fronts", "Weather moves in twenty-minute steps along a front: clear, cloudy, overcast, rain. Falling pressure ahead of rain gets fish feeding; rising pressure after it makes them sulk."),
            ("Season and water", "Water temperature follows the calendar. Each species has a comfort range; the one that stands out right now is shown with the lure it likes best."),
            ("Tide on the coast", "Salt water follows a real twelve-hour-and-twenty-five-minute tide. Moving water fishes best, especially near spring tides."),
        ],
        "titleSuffix": " — Lunkercast",
        "biteTitle": "Today’s bite — live fishing forecast", "biteDesc": "Live bite forecast for every water in Lunkercast: feeding spells, weather, pressure, water temperature and tide, from the same clock as the game.",
        "luresTitle": "Lures — the tackle box", "luresDesc": "Nine lures in Lunkercast and how to fish each one: spinner, minnow, Texas rig, popper, frog, crankbait, glow spoon, football jig and drop shot.",
        "fishTitle": "Fish — field guide", "fishDesc": "Fifty-two species in Lunkercast, from largemouth bass to giant trevally: medal weights, best lures and where to find them.",
        "watersTitle": "Waters — fifty fishing spots around the world", "watersDesc": "Fifty waters in Lunkercast, in ten parts of the world: lakes, trout streams, fjords, mangroves, jungle reservoirs, a coral atoll and the open sea.",
        "helpTitle": "Help and support", "helpDesc": "Backup and new phones, sound, battery, friend challenges and how to reach us.",
        "lureDesc": "How to fish the {name} in Lunkercast: {how}",
        "fishPageDesc": "{name} in Lunkercast: medal weights, best lures and where to find it. {about}",
        "waterDesc": "{name} in Lunkercast: {note} Fish here: {fish}.",
    },
    "zh": {
        "home": "首页", "bite": "今日鱼情", "lures": "饵盒", "fish": "图鉴", "waters": "钓点", "help": "帮助",
        "nav": [("bite", "鱼情"), ("lures", "饵盒"), ("fish", "图鉴"), ("waters", "钓点"), ("help", "帮助")],
        "more": "更多", "allLures": "全部拟饵", "allFish": "全部鱼种", "allWaters": "全部钓点", "fullBite": "完整鱼情 →",
        "explore": "逛一逛", "exploreLures": "9 种饵，各自在水里怎么走。", "exploreFish": "52 种鱼的个头和脾气。",
        "exploreWaters": "50 个钓点，从江南水闸到珊瑚环礁。",
        "lureHow": "怎么用", "lureEats": "爱吃它的鱼", "lureSpecs": "参数", "unlockAt": "解锁等级",
        "fishAbout": "关于这种鱼", "fishSizes": "勋章重量", "fishLures": "最爱的饵", "fishWhere": "在哪钓",
        "fishTemp": "喜欢的水温", "sameWater": "同一片水里还有",
        "waterFish": "这里的鱼", "waterBite": "这里此刻的鱼口", "waterLures": "这里好用的饵",
        "biteHow": "鱼情是怎么算的",
        "biteText": [
            ("鱼口时段", "鱼是一阵一阵开口的。每个钓点每 6 分钟换一段，沉寂、普通或爆口，交替时有 90 秒过渡；大约四分之一的时段是爆口。柱状图显示接下来一小时。"),
            ("天气和锋面", "天气每 20 分钟变一步，随锋面在晴、多云、阴、雨之间走。下雨前气压下降，鱼开口；雨后气压回升，鱼偏懒。"),
            ("季节和水温", "水温跟着日历走。每种鱼有自己喜欢的水温，当季最突出的鱼会和它最爱的饵一起显示。"),
            ("海边潮水", "有潮水的钓点按真实的潮汐走，一个周期 12 小时 25 分。流水时最好钓，大潮前后更明显。"),
        ],
        "titleSuffix": " — 一竿巨物",
        "biteTitle": "今日鱼情 — 实时钓鱼预报", "biteDesc": "一竿巨物各钓点的实时鱼情：鱼口时段、天气、气压、水温和潮水，和游戏用的是同一个时钟。",
        "luresTitle": "饵盒 — 9 种拟饵和用法", "luresDesc": "一竿巨物里的 9 种拟饵和各自的用法：亮片、米诺、德州软虫、波爬、雷蛙、摇滚饵、夜光匙、铅头钩和倒吊。",
        "fishTitle": "鱼种图鉴", "fishDesc": "一竿巨物里的 52 种鱼，从大口黑鲈到浪人鲹：勋章重量、最爱的饵和在哪钓。",
        "watersTitle": "钓点 — 世界各地 50 个水域", "watersDesc": "一竿巨物的 50 个钓点，遍布世界 10 个地区：湖泊、鳟鱼溪、峡湾、红树林、雨林水库、珊瑚环礁和外海。",
        "helpTitle": "帮助和支持", "helpDesc": "进度备份和换手机、声音、发热、好友挑战，以及怎么联系我们。",
        "lureDesc": "一竿巨物里{name}的用法：{how}",
        "fishPageDesc": "一竿巨物里的{name}：勋章重量、最爱的饵和在哪钓。{about}",
        "waterDesc": "一竿巨物的{name}：{note}这里的鱼：{fish}。",
    },
}

SECTION_PATH = {"bite": "bite/", "lures": "lures/", "fish": "fish/", "waters": "waters/", "help": "help/"}


def base(k):
    return "/" if k == "en" else "/zh/"


def url(k, rel=""):
    return base(k) + rel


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


def fish_url(k, sid):
    return url(k, f"fish/{SLUG_FISH[sid]}/")


def lure_url(k, lid):
    return url(k, f"lures/{SLUG_LURE[lid]}/")


def water_url(k, sid):
    return url(k, f"waters/{SLUG_SPOT[sid]}/")


def joinlist(items, k):
    return ("、" if k == "zh" else ", ").join(items)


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


def phr(text, force=False):
    """Chinese: wrap each clause (ending in ，；。：！？) so a line breaks between clauses, not inside a phrase."""
    if not re.search(r"[\u4e00-\u9fff]", text) or "<" in text or (len(text) > 30 and not force):
        return text  # long paragraphs read better as normal prose
    parts = [x for x in re.split(r"(?<=[，；。：！？])", text) if x]
    return "".join(f'<span class="phr">{x}</span>' for x in parts)


def sec_head(label, title, sub=None, tag="h2", link=None):
    label = re.sub(r"^\d+\s*·\s*", "", label or "")
    intro = f'<p class="sec-intro">{phr(sub)}</p>' if sub else ""
    more = f'<a class="sec-more" href="{link[0]}">{link[1]}</a>' if link else ""
    return f'''<div class="sec-head">
          <p class="sec-eyebrow">{label}</p>
          <div class="sec-title-row"><{tag}>{title}</{tag}>{intro}{more}</div>
        </div>'''


def tier_row(sizes, t):
    cells = "".join(f'<li class="t{i}"><b>{t["tiers"][i]}</b><span>{kg_short(w)}</span></li>' for i, w in enumerate(sizes))
    return f'<ol class="tiers">{cells}</ol>'


# ---------------------------------------------------------------- shared page frame

def layout(k, rel, title, desc, body, section=None, crumbs=None, image="/assets/media/catch-bass.jpg",
           home=False, scripts=(), jsonld=None):
    t, u = T[k], U[k]
    zh = k == "zh"
    other = "zh" if k == "en" else "en"
    here, there = url(k, rel), url(other, rel)
    full_title = title if home else title + u["titleSuffix"]
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a href="{url(k, SECTION_PATH[key])}"{cur if key == section else ""}>{label}</a>'
        for key, label in u["nav"])
    lang_script = '' if zh else f'''<script>
    try {{ var pick = localStorage.getItem("lang");
      if (!pick && /^zh/i.test((navigator.languages && navigator.languages[0]) || navigator.language || "")) location.replace("{there}" + location.hash);
    }} catch (e) {{}}
  </script>'''
    crumb_html, ld = "", []
    if crumbs:
        items = [(u["home"], url(k))] + crumbs
        crumb_html = '<nav class="crumbs" aria-label="breadcrumb"><ol>' + "".join(
            (f'<li><a href="{h}">{html.escape(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{html.escape(n)}</li>')
            for i, (n, h) in enumerate(items)) + '</ol></nav>'
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(items)]})
    if jsonld:
        ld.append(jsonld)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    robots = "" if INDEXABLE else '<meta name="robots" content="noindex" />'
    extra = "".join(f'<script src="/assets/{s}?v={VER}" defer></script>' for s in scripts)
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{html.escape(desc)}" />
  {robots}
  <meta name="theme-color" content="#0b1614" />
  <link rel="canonical" href="{SITE}{here}" />
  <link rel="alternate" hreflang="en" href="{SITE}{url('en', rel)}" />
  <link rel="alternate" hreflang="zh-Hans" href="{SITE}{url('zh', rel)}" />
  <link rel="alternate" hreflang="x-default" href="{SITE}{url('en', rel)}" />
  <meta property="og:title" content="{html.escape(full_title)}" />
  <meta property="og:description" content="{html.escape(desc)}" />
  <meta property="og:image" content="{SITE}{image}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{SITE}{here}" />
  <meta property="og:locale" content="{'zh_CN' if zh else 'en_US'}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="/favicon.png" type="image/png" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  {lang_script}
  <link rel="stylesheet" href="/assets/site.css?v={VER}" />
  {ld_html}
</head>
<body class="{'home' if home else 'sub'}">
  <header class="top">
    <div class="wrap">
      <a class="brand" href="{url(k)}"><img src="/assets/img/icon.jpg" alt="" />{t["brand"]}</a>
      <nav aria-label="{'主导航' if zh else 'Primary'}">{nav}
        <a class="lang" href="{there}" hreflang="{t["otherLang"]}" lang="{t["otherLang"]}" onclick="try{{localStorage.setItem('lang','{t["otherKey"]}')}}catch(e){{}}">{t["otherLabel"]}</a>
      </nav>
    </div>
  </header>
  <main>
    {('<div class="wrap">' + crumb_html + '</div>') if crumb_html else ''}
{body}
  </main>
  <footer class="foot">
    <div class="wrap">
      <span>© 2026 {t["brand"]}</span>
      <a href="{url(k, 'bite/')}">{u["bite"]}</a>
      <a href="{url(k, 'lures/')}">{u["lures"]}</a>
      <a href="{url(k, 'fish/')}">{u["fish"]}</a>
      <a href="{url(k, 'waters/')}">{u["waters"]}</a>
      <a href="{url(k, 'help/')}">{u["help"]}</a>
      <a href="{url(k, 'privacy/')}">{t["privacy"]}</a>
      <a href="https://sdkpod.com/{'zh' if zh else 'en'}/" target="_blank" rel="noopener">{t["made"]}</a>
    </div>
  </footer>
  {extra}
</body>
</html>
'''


# ---------------------------------------------------------------- reusable sections

def forecast_block(k, spot=None):
    zh = k == "zh"
    data_spot = f' data-spot="{spot}"' if spot else ""
    return f'''<div id="fc" class="fc" data-lang="{k}"{data_spot}>
          <div class="fc-spots" role="tablist" aria-label="{T[k]["f_title"]}"></div>
          <div class="fc-main"><noscript>{'需要开启 JavaScript 才能看到实时鱼情。' if zh else 'Turn on JavaScript to see the live bite.'}</noscript></div>
        </div>'''


def catch_cards(k):
    t = T[k]
    zh = k == "zh"
    out = []
    for idx, (img, sid, w, cm, lid, spot, tier, badge) in enumerate(CATCHES):
        name = t["legendName"] if sid == "legend" else sp_name(sid, k)
        sub = sp_name("smallmouthBass", k) if sid == "legend" else ""
        fid = "smallmouthBass" if sid == "legend" else sid
        badges = f'<span class="tag tier-{tier}">{t["tier_key"][tier]}</span>'
        if badge == "legend":
            badges = f'<span class="tag legend">♛ {t["legend"]}</span>' + badges
        if badge == "golden":
            badges = f'<span class="tag golden">✦ {t["golden"]}</span>' + badges
        cm_txt = f"{cm}\u00a0cm" if zh else f"{cm}\u00a0cm ({cm / 2.54:.1f}\u00a0in)"
        cw, ch, crop = CATCH_META.get(img, (900, 955, ""))
        feat = " catch-feature" if idx == 0 else ""
        out.append(f'''
        <figure class="catch{feat} {crop}">
          <div class="catch-media">
            <img src="/assets/media/{img}" width="{cw}" height="{ch}" loading="lazy" decoding="async" alt="{html.escape(name)}" />
            <div class="badges">{badges}</div>
          </div>
          <figcaption>
            <h3><a href="{fish_url(k, fid)}">{html.escape(name)}</a>{f' <small>{html.escape(sub)}</small>' if sub else ''}</h3>
            <p class="num"><span>{kg(w, k)}</span> <span class="sep" aria-hidden="true">·</span> <span>{cm_txt}</span></p>
            <p class="meta"><a href="{lure_url(k, lid)}">{html.escape(lure_name(lid, k))}</a> · <a href="{water_url(k, spot)}">{html.escape(spot_name(spot, k))}</a></p>
          </figcaption>
        </figure>''')
    return "".join(out)


def lure_box(k):
    t, u = T[k], U[k]
    zh = k == "zh"
    btns, panels = [], []
    for i, l in enumerate(LURES):
        lid = l[0]
        eaters = [s for s in SPECIES if lid in s[5]]
        eat_html = joinlist([f'<a href="{fish_url(k, s[0])}">{html.escape(sp_name(s[0], k))}</a>' for s in eaters], k)
        depth = (t["surface"] if l[3] == "surface" else f"{l[3]} m")
        btns.append(f'<button type="button" class="lure-btn" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="lp-{lid}" id="lb-{lid}" data-lure="{lid}">{lure_svg(lid)}<span>{html.escape(lure_name(lid, k, True))}</span></button>')
        panels.append(f'''
        <div class="lure-panel" role="tabpanel" id="lp-{lid}" aria-labelledby="lb-{lid}"{'' if i == 0 else ' hidden'}>
          <div class="lure-head">
            <div class="lure-title">{lure_svg(lid, "lure-big")}<div><h3><a href="{lure_url(k, lid)}">{html.escape(lure_name(lid, k))}</a></h3></div></div>
            <ul class="specs"><li><b>{t["weight"]}</b><span>{l[2]:g} g</span></li><li><b>{t["depth"]}</b><span>{depth}</span></li><li><b>{t["unlock"]}</b><span>{l[1]}</span></li></ul>
          </div>
          <div class="retrieve-wrap">{retrieve_svg(lid, k)}</div>
          <div class="lure-notes">
            <p class="how">{phr(html.escape(l[7] if zh else l[6]))}</p>
            {f'<p class="eats"><b>{t["eats"]}</b> {eat_html}</p>' if eaters else ''}
            <p class="more-link"><a href="{lure_url(k, lid)}">{html.escape(lure_name(lid, k))} →</a></p>
          </div>
        </div>''')
    return f'''<div class="tacklebox">
          <div class="lure-grid" role="tablist" aria-label="{t["lure_title"]}">{"".join(btns)}</div>
          <div class="lure-stage">{"".join(panels)}</div>
        </div>'''


def fish_card(k, sid, heading="h3"):
    t = T[k]
    s = SP[sid]
    spots = [sp[0] for sp in SPOTS if sid in sp[2]]
    lures = "".join(f'<li><a href="{lure_url(k, x)}">{lure_svg(x, "mini")}<span>{html.escape(lure_name(x, k, True))}</span></a></li>' for x in s[5])
    where = joinlist([f'<a href="{water_url(k, x)}">{html.escape(spot_name(x, k))}</a>' for x in spots[:3]], k)
    if len(spots) > 3:
        more = f"等\u00a0{len(spots)}\u00a0处" if k == "zh" else f"+{len(spots) - 3}\u00a0more"
        where += f' <a href="{fish_url(k, sid)}#where">{more}</a>'
    return f'''
        <article class="fish">
          <a class="fish-media" href="{fish_url(k, sid)}" tabindex="-1" aria-hidden="true"><img src="/assets/fish/{sid}.jpg" width="520" height="303" loading="lazy" decoding="async" alt="" /></a>
          <div class="fish-body">
            <div class="fish-head">
              <{heading}><a href="{fish_url(k, sid)}">{html.escape(sp_name(sid, k))}</a></{heading}>
              <p class="sci">{s[3]}</p>
            </div>
            {tier_row(s[4], t)}
            <div class="fish-meta">
              <p class="row"><b>{t["best"]}</b></p><ul class="fav">{lures}</ul>
              <p class="row where"><b>{t["where"]}</b> <span>{where}</span></p>
            </div>
          </div>
        </article>'''


def spot_card(k, sid):
    zh = k == "zh"
    _, lvl, fish, en, zhn, note_en, note_zh = SPOT[sid]
    names = joinlist([sp_name(f, k) for f in fish], k)
    return f'''
        <a class="spot" href="{water_url(k, sid)}">
          <img src="/assets/media/spot-{sid}.jpg" width="611" height="760" loading="lazy" decoding="async" alt="{html.escape(zhn if zh else en)}" />
          <span class="lv">Lv {lvl}</span>
          <div class="spot-body">
            <h3>{html.escape(zhn if zh else en)}</h3>
            <p>{phr(html.escape(note_zh if zh else note_en))}</p>
            <p class="fishes">{html.escape(names)}</p>
          </div>
        </a>'''


def play_block(k):
    t = T[k]
    play = "".join(f'<li><span class="step">{i + 1:02d}</span><h3>{a}</h3><p>{phr(b)}</p></li>' for i, (a, b) in enumerate(t["play"]))
    return f'''<div class="play-layout">
          <div class="play-main">
            <ol class="play">{play}</ol>
            <div class="challenge-promo">
              <h3>{t["ch_title"]}</h3>
              <p>{phr(t["ch_text"])}</p>
            </div>
          </div>
          <div class="play-media">
            <img class="fight-video" src="/assets/media/fight-poster.jpg" width="720" height="900" loading="lazy" alt="" />
          </div>
        </div>'''


# ---------------------------------------------------------------- pages

def page_home(k):
    t, u = T[k], U[k]
    zh = k == "zh"
    badges = "".join(f"<li>{b}</li>" for b in t["badges"])
    explore = "".join(f'''
          <a class="explore-card" href="{url(k, rel)}">
            <img src="{img}" alt="" loading="lazy" decoding="async" />
            <div><h3>{title}</h3><p>{phr(text)}</p></div>
          </a>''' for rel, img, title, text in (
        ("lures/", "/assets/media/catch-bass.jpg", u["lures"], u["exploreLures"]),
        ("fish/", "/assets/media/catch-legendCatch.jpg", u["fish"], u["exploreFish"]),
        ("waters/", "/assets/media/spot-rockyJetty.jpg", u["waters"], u["exploreWaters"])))
    app_ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": t["brand"], "alternateName": "Lunkercast" if zh else "一竿巨物",
              "description": t["desc"], "url": SITE + url(k), "image": SITE + "/assets/img/icon.jpg", "inLanguage": t["lang"],
              "gamePlatform": "iOS", "applicationCategory": "GameApplication", "operatingSystem": "iOS 18",
              "genre": ["Simulation", "Sports", "Fishing"]}
    body = f'''    <section class="hero">
      <div class="hero-media" aria-hidden="true"></div>
      <script src="/assets/hero-gl.js?v={VER}" defer></script>
      <div class="hero-shade" aria-hidden="true"></div>
      <div class="wrap hero-inner">
        <div class="hero-copy">
          <p class="kicker">{t["kicker"]}</p>
          <h1>{t["h1"]}</h1>
          <p class="lede">{phr(t["lede"], True)}</p>
          <ul class="chips">{badges}</ul>
          <div class="cta"><a class="btn" aria-disabled="true">{t["cta"]}</a><a class="btn ghost" href="#forecast">{t["cta2"]}</a></div>
        </div>
      </div>
    </section>

    <section id="forecast" class="band band-alt forecast">
      <div class="wrap">
        {sec_head(t["f_label"], t["f_title"], t["f_sub"], link=(url(k, "bite/"), u["fullBite"]))}
        {forecast_block(k)}
      </div>
    </section>

    <section id="wall" class="band band-base wall">
      <div class="wrap">
        {sec_head(t["wall_label"], t["wall_title"], t["wall_sub"])}
        <div class="catch-grid">{catch_cards(k)}</div>
      </div>
    </section>

    <section class="band band-alt explore-band">
      <div class="wrap">
        {sec_head(u["more"], u["explore"])}
        <div class="explore-grid">{explore}</div>
      </div>
    </section>

    <section id="play" class="band band-base play-band">
      <div class="wrap">
        {sec_head(t["play_label"], t["play_title"], t["play_sub"])}
        {play_block(k)}
      </div>
    </section>'''
    return layout(k, "", t["title"], t["desc"], body, home=True,
                  scripts=("game-data.js", "forecast.js", "app.js"), jsonld=app_ld)


def page_bite(k):
    t, u = T[k], U[k]
    expl = "".join(f'<div class="explain"><h3>{a}</h3><p>{phr(b)}</p></div>' for a, b in u["biteText"])
    body = f'''    <section class="band band-alt forecast page-first">
      <div class="wrap">
        {sec_head(t["f_label"], t["f_title"], t["f_sub"], tag="h1")}
        {forecast_block(k)}
      </div>
    </section>
    <section class="band band-base">
      <div class="wrap">
        {sec_head("", u["biteHow"])}
        <div class="explain-grid">{expl}</div>
      </div>
    </section>'''
    return layout(k, "bite/", u["biteTitle"], u["biteDesc"], body, section="bite", crumbs=[(u["bite"], url(k, "bite/"))],
                  scripts=("game-data.js", "forecast.js", "app.js"))


def page_lures(k):
    t, u = T[k], U[k]
    cards = "".join(f'''
          <a class="lure-card" href="{lure_url(k, l[0])}">{lure_svg(l[0], "lure-big")}
            <h2>{html.escape(lure_name(l[0], k))}</h2><p>{phr(html.escape(l[7] if k == "zh" else l[6]))}</p></a>''' for l in LURES)
    body = f'''    <section class="band band-alt lures page-first">
      <div class="wrap">
        {sec_head(t["lure_label"], t["lure_title"], t["lure_sub"], tag="h1")}
        {lure_box(k)}
      </div>
    </section>
    <section class="band band-base">
      <div class="wrap">
        {sec_head("", u["allLures"])}
        <div class="lure-cards">{cards}</div>
      </div>
    </section>'''
    return layout(k, "lures/", u["luresTitle"], u["luresDesc"], body, section="lures", crumbs=[(u["lures"], url(k, "lures/"))],
                  scripts=("app.js",))


def page_lure(k, lid):
    t, u = T[k], U[k]
    zh = k == "zh"
    l = LU[lid]
    name = lure_name(lid, k)
    how = l[7] if zh else l[6]
    depth = (t["surface"] if l[3] == "surface" else f"{l[3]} m")
    eaters = [s[0] for s in SPECIES if lid in s[5]]
    cards = "".join(fish_card(k, s) for s in eaters)
    others = "".join(f'<a class="lure-chip" href="{lure_url(k, x[0])}">{lure_svg(x[0], "mini")}<span>{html.escape(lure_name(x[0], k, True))}</span></a>' for x in LURES if x[0] != lid)
    body = f'''    <section class="band band-alt page-first">
      <div class="wrap detail">
        <div class="detail-head">
          {lure_svg(lid, "lure-hero")}
          <div>
            <p class="sec-eyebrow">{u["lures"]}</p>
            <h1>{html.escape(name)}</h1>
            <ul class="specs big"><li><b>{t["weight"]}</b><span>{l[2]:g} g</span></li><li><b>{t["depth"]}</b><span>{depth}</span></li><li><b>{u["unlockAt"]}</b><span>{l[1]}</span></li></ul>
          </div>
        </div>
        <div class="retrieve-wrap big">{retrieve_svg(lid, k)}</div>
        <h2>{u["lureHow"]}</h2>
        <p class="lead-text">{phr(html.escape(how))}</p>
      </div>
    </section>
    <section class="band band-base">
      <div class="wrap">
        {sec_head("", u["lureEats"])}
        <div class="fish-grid">{cards}</div>
        <div class="chip-row">{others}</div>
      </div>
    </section>'''
    desc = u["lureDesc"].format(name=name, how=how)
    return layout(k, f"lures/{SLUG_LURE[lid]}/", name, desc, body, section="lures",
                  crumbs=[(u["lures"], url(k, "lures/")), (name, lure_url(k, lid))])


def page_fish_index(k):
    t, u = T[k], U[k]
    body = f'''    <section class="band band-base species page-first">
      <div class="wrap">
        {sec_head(t["species_label"], t["species_title"], t["species_sub"], tag="h1")}
        <div class="fish-grid">{"".join(fish_card(k, s[0], "h2") for s in SPECIES)}</div>
      </div>
    </section>'''
    return layout(k, "fish/", u["fishTitle"], u["fishDesc"], body, section="fish", crumbs=[(u["fish"], url(k, "fish/"))])


def page_fish(k, sid):
    t, u = T[k], U[k]
    zh = k == "zh"
    s = SP[sid]
    name = sp_name(sid, k)
    about = FISH_DESC[sid][1 if zh else 0]
    lo, hi = COMFORT[sid]
    temp = f"{lo}–{hi}\u00a0°C" if zh else f"{round(lo * 9 / 5 + 32)}–{round(hi * 9 / 5 + 32)}\u00a0°F ({lo}–{hi}\u00a0°C)"
    spots = [sp[0] for sp in SPOTS if sid in sp[2]]
    lures = "".join(f'<a class="lure-chip" href="{lure_url(k, x)}">{lure_svg(x, "mini")}<span>{html.escape(lure_name(x, k))}</span></a>' for x in s[5])
    where = "".join(spot_card(k, x) for x in spots)
    # The fish met most often in the same waters, six at most.
    shared = Counter(f for sp in spots for f in SPOT[sp][2] if f != sid)
    mates = sorted(shared, key=lambda f: (-shared[f], list(SP).index(f)))[:6]
    mate_cards = "".join(fish_card(k, f) for f in mates)
    body = f'''    <section class="band band-alt page-first">
      <div class="wrap detail">
        <div class="detail-head fish-detail-head">
          <img class="fish-hero" src="/assets/fish/{sid}.jpg" width="520" height="303" alt="{html.escape(name)}" />
          <div>
            <p class="sec-eyebrow">{u["fish"]}</p>
            <h1>{html.escape(name)}</h1>
            <p class="sci">{s[3]}</p>
          </div>
        </div>
        <h2>{u["fishAbout"]}</h2>
        <p class="lead-text">{phr(html.escape(about))}</p>
        <div class="detail-grid">
          <div><h2>{u["fishSizes"]}</h2>{tier_row(s[4], t)}</div>
          <div><h2>{u["fishTemp"]}</h2><p class="big-num">{temp}</p></div>
        </div>
        <h2>{u["fishLures"]}</h2>
        <div class="chip-row">{lures}</div>
      </div>
    </section>
    <section id="where" class="band band-base">
      <div class="wrap">
        {sec_head("", u["fishWhere"])}
        <div class="spot-grid small">{where}</div>
      </div>
    </section>
    {f"""<section class="band band-alt">
      <div class="wrap">
        {sec_head("", u["sameWater"])}
        <div class="fish-grid">{mate_cards}</div>
      </div>
    </section>""" if mates else ""}'''
    desc = u["fishPageDesc"].format(name=name, about=about)
    return layout(k, f"fish/{SLUG_FISH[sid]}/", name, desc, body, section="fish", image=f"/assets/fish/{sid}.jpg",
                  crumbs=[(u["fish"], url(k, "fish/")), (name, fish_url(k, sid))])


def page_waters(k):
    t, u = T[k], U[k]
    name = 2 if k == "zh" else 1
    nav = "".join(f'<a href="#{r[0]}">{html.escape(r[name])}</a>' for r in REGIONS)
    groups = "".join(f'''<section class="region" id="{r[0]}">
          <h2>{html.escape(r[name])}</h2>
          <div class="spot-grid">{"".join(spot_card(k, s) for s in r[3])}</div>
        </section>''' for r in REGIONS)
    body = f'''    <section class="band band-alt spots-band page-first">
      <div class="wrap">
        {sec_head(t["spots_label"], t["spots_title"], t["spots_sub"], tag="h1")}
        <nav class="region-nav" aria-label="{u["waters"]}">{nav}</nav>
        {groups}
      </div>
    </section>'''
    return layout(k, "waters/", u["watersTitle"], u["watersDesc"], body, section="waters", crumbs=[(u["waters"], url(k, "waters/"))])


def page_water(k, sid):
    t, u = T[k], U[k]
    zh = k == "zh"
    _, lvl, fish, en, zhn, note_en, note_zh = SPOT[sid]
    name = zhn if zh else en
    note = SPOT_TEXT[sid][1 if zh else 0]
    lure_ids = []
    for f in fish:
        for x in SP[f][5]:
            if x not in lure_ids:
                lure_ids.append(x)
    lures = "".join(f'<a class="lure-chip" href="{lure_url(k, x)}">{lure_svg(x, "mini")}<span>{html.escape(lure_name(x, k))}</span></a>' for x in lure_ids)
    body = f'''    <section class="water-hero page-first">
      <img src="/assets/media/spot-{sid}.jpg" width="611" height="760" alt="" />
      <div class="water-hero-shade"></div>
      <div class="wrap">
        <p class="sec-eyebrow">{u["waters"]} · Lv {lvl}</p>
        <h1>{html.escape(name)}</h1>
        <p class="lead-text">{phr(html.escape(note))}</p>
      </div>
    </section>
    <section class="band band-alt forecast">
      <div class="wrap">
        {sec_head("", u["waterBite"], link=(url(k, "bite/"), u["fullBite"]))}
        {forecast_block(k, sid)}
      </div>
    </section>
    <section class="band band-base">
      <div class="wrap">
        {sec_head("", u["waterFish"])}
        <div class="fish-grid">{"".join(fish_card(k, f) for f in fish)}</div>
        <h2 class="sub-h">{u["waterLures"]}</h2>
        <div class="chip-row">{lures}</div>
      </div>
    </section>'''
    desc = u["waterDesc"].format(name=name, note=note, fish=joinlist([sp_name(f, k) for f in fish], k))
    return layout(k, f"waters/{SLUG_SPOT[sid]}/", name, desc, body, section="waters", image=f"/assets/media/spot-{sid}.jpg",
                  crumbs=[(u["waters"], url(k, "waters/")), (name, water_url(k, sid))], scripts=("game-data.js", "forecast.js", "app.js"))


def page_help(k):
    t, u = T[k], U[k]
    faq = "".join(f'<details open><summary>{a}</summary><p>{b}</p></details>' for a, b in t["faq"])
    body = f'''    <section class="band band-alt support-band page-first">
      <div class="wrap support-layout">
        {sec_head(t["help_label"], t["help_title"], t["help_sub"], tag="h1")}
        <div class="faq">{faq}</div>
      </div>
    </section>
    <section class="band band-base play-band">
      <div class="wrap">
        {sec_head(t["play_label"], t["play_title"], t["play_sub"])}
        {play_block(k)}
      </div>
    </section>'''
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", b)}} for a, b in t["faq"]]}
    return layout(k, "help/", u["helpTitle"], u["helpDesc"], body, section="help", crumbs=[(u["help"], url(k, "help/"))], jsonld=faq_ld)


# ---------------------------------------------------------------- output

def all_pages():
    pages = [("", page_home), ("bite/", page_bite), ("lures/", page_lures), ("fish/", page_fish_index),
             ("waters/", page_waters), ("help/", page_help)]
    pages += [(f"lures/{SLUG_LURE[l[0]]}/", lambda k, lid=l[0]: page_lure(k, lid)) for l in LURES]
    pages += [(f"fish/{SLUG_FISH[s[0]]}/", lambda k, sid=s[0]: page_fish(k, sid)) for s in SPECIES]
    pages += [(f"waters/{SLUG_SPOT[s[0]]}/", lambda k, sid=s[0]: page_water(k, sid)) for s in SPOTS]
    return pages


def write(rel_dir, text):
    path = os.path.join(ROOT, rel_dir, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def sitemap(rels):
    rels = rels + ["privacy/"]
    rows = []
    for rel in rels:
        for k in ("en", "zh"):
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{url(kk, rel)}"/>' for h, kk in (("en", "en"), ("zh-Hans", "zh")))
            rows.append(f"  <url><loc>{SITE}{url(k, rel)}</loc>{alts}</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def game_data_js():
    """What forecast.js and app.js need to know about each water and fish."""
    spots = {s["id"]: {"region": s["region"], "name": s["short"], "shift": s["shiftMinutes"] * 60, "wind": s["wind"], "stream": s["stream"],
                       "tidal": s["tidal"], "water": s["water"], "species": s["species"]} for s in GAME["spots"]}
    fish = {f["id"]: {"name": f["name"], "comfort": f["comfort"], "cold": f["cold"], "bass": f["bass"]} for f in GAME["species"]}
    data = json.dumps({"regions": GAME["regions"], "spots": spots, "species": fish}, ensure_ascii=False, separators=(",", ":"))
    return ("// Written by build/build.py from build/game.json. Do not edit.\n"
            f"(typeof window !== \"undefined\" ? window : globalThis).LunkerGame = {data};\n")


def main():
    pages = all_pages()
    with open(os.path.join(ROOT, "assets", "game-data.js"), "w", encoding="utf-8") as f:
        f.write(game_data_js())
    for rel, fn in pages:
        for k in ("en", "zh"):
            write(url(k, rel).lstrip("/"), fn(k))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap([p[0] for p in pages]))
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"wrote {len(pages) * 2} pages and sitemap.xml")


if __name__ == "__main__":
    main()
