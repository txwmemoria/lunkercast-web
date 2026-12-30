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
from data import GAME, REGIONS, SPOT_TEXT, SPOTS, SPECIES, LURES, T, FISH_DESC, COMFORT, SLUG_FISH, SLUG_LURE, SLUG_SPOT  # noqa: E402
from lures_svg import DRAW, PATH  # noqa: E402
from art import ART, FISH as FISH_ART  # noqa: E402
import home  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
SITE = "https://lunkercast.com"
VER = "35"
# Flip to True at App Store launch: drops the noindex tag from every page. The sitemap is ready either way.
INDEXABLE = False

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
    w, h = ART["lures"][lid]
    return f'<img class="{cls} l-{lid}" src="/assets/art/lures/{lid}.webp" width="{w}" height="{h}" alt="" loading="lazy" decoding="async" />'


def fish_img(sid, cls="", alt="", lazy=True):
    a = FISH_ART[sid]
    later = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img class="cut {cls}" src="/assets/art/fish/{sid}.webp" width="{a["w"]}" height="{a["h"]}" alt="{html.escape(alt)}"{later} />'


def retrieve_svg(lid, k):
    """A cut through the water: the lure's own model runs along the path it takes in the game."""
    d, dur = PATH[lid]
    zh = k == "zh"
    w, h = ART["lures"][lid]
    wide = 44 if lid != "dropShot" else 32
    tall = wide * h / w
    # Models face left; the retrieve runs to the right, towards the rod. The line ties on at the nose.
    pic = f'<image href="/assets/art/lures/{lid}.webp" width="{wide}" height="{tall:.1f}" transform="scale(-1 1) translate({-wide / 2} {-tall / 2 if lid != "dropShot" else -6:.1f})"/>'
    # The fish that likes it best comes along behind and below, still a shadow.
    fan = next((x[0] for x in SPECIES if lid in x[5][:1]), next((x[0] for x in SPECIES if lid in x[5]), None))
    shadow = ""
    if fan and lid != "dropShot":
        long, drop = 82, 26 if lid in ("popper", "frog") else 3
        deep = long * FISH_ART[fan]["h"] / FISH_ART[fan]["w"]
        shadow = (f'<g class="runner chaser" opacity=".5"><image href="/assets/art/fish/{fan}.webp" width="{long}" height="{deep:.1f}" x="{-long - 26}" y="{drop - deep / 2:.1f}" style="filter:brightness(.42) saturate(.6)"/>'
                  f'<animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></g>')
    rays = "".join(f'<path d="M{x},24 l{w0},0 l{-46 - w0},96 l{-w0 * 2.4:.0f},0z" fill="url(#ray-{lid})"/>' for x, w0 in ((120, 10), (176, 22), (232, 8), (286, 26)))
    things = ""
    if lid == "frog":
        things = "".join(f'<ellipse cx="{x}" cy="25" rx="15" ry="2.6" fill="#4d7a35"/>' for x in (62, 118, 176, 236))
    if lid == "crankbait":
        things = '<path d="M112,114 q8,-15 24,-13 q18,2 22,13z" fill="#4c5a50"/>'
    if lid == "softPlasticTexas":
        things = "".join(f'<path d="M{x},113 q-7,-20 1,-34 M{x + 4},113 q6,-16 0,-28 M{x - 4},113 q-2,-12 -7,-20" fill="none" stroke="#2f6a45" stroke-width="2" stroke-linecap="round"/>' for x in (86, 172, 246))
    label = "水面" if zh else "surface"
    bottom = "水底" if zh else "bottom"
    return f'''<svg class="retrieve" viewBox="0 0 320 130" role="img" aria-label="{html.escape(lure_name(lid, k))}">
  <defs><linearGradient id="water-{lid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb8b0"/><stop offset=".4" stop-color="#1f7478"/><stop offset="1" stop-color="#083f46"/></linearGradient>
    <linearGradient id="ray-{lid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d7fff1" stop-opacity=".34"/><stop offset="1" stop-color="#d7fff1" stop-opacity="0"/></linearGradient>
    <linearGradient id="bed-{lid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f7a6c"/><stop offset="1" stop-color="#23524f"/></linearGradient></defs>
  <rect width="320" height="25" fill="#dbe9e6"/><rect y="24" width="320" height="106" fill="url(#water-{lid})"/>{rays}
  <path d="M0,113 Q80,107 160,113 T320,112 V130 H0Z" fill="url(#bed-{lid})"/>
  <path d="M0,24 H320" stroke="#f4fbf9" stroke-width="1"/>{things}
  <path class="track" d="{d}" fill="none" stroke="#eafaf4" stroke-width=".8" stroke-dasharray="1.5 3.5" opacity=".75"/>
  <text x="314" y="10" text-anchor="end">{label}</text><text x="6" y="125" class="low">{bottom}</text>
  {shadow}
  <g class="runner">{pic}<animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></g>
</svg>'''


def phr(text, force=False):
    """Chinese: wrap each clause (ending in ，；。：！？) so a line breaks between clauses, not inside a phrase."""
    if not re.search(r"[\u4e00-\u9fff]", text) or "<" in text or (len(text) > 30 and not force):
        return text  # long paragraphs read better as normal prose
    parts = [x for x in re.split(r"(?<=[，；。：！？])", text) if x]
    return "".join(f'<span class="phr">{x}</span>' for x in parts)


def sec_head(label, title, sub=None, tag="h2", link=None):
    intro = f'<p>{phr(sub, True)}</p>' if sub else ""
    more = f'<a class="more" href="{link[0]}">{link[1].replace(" →", "")}</a>' if link else ""
    return f'''<div class="head"><{tag}>{phr(title)}</{tag}>{intro}{more}</div>'''


def tier_row(sizes, t):
    cells = "".join(f'<li class="t{i}"><b>{t["tiers"][i]}</b><span>{kg_short(w)}</span></li>' for i, w in enumerate(sizes))
    return f'<ol class="tiers">{cells}</ol>'


# ---------------------------------------------------------------- shared page frame

def layout(k, rel, title, desc, body, section=None, crumbs=None, image="/assets/art/share.jpg",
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
  <meta name="theme-color" content="#0a4a50" />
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
  <link rel="stylesheet" href="/assets/font.css" />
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


def lure_box(k):
    t, u = T[k], U[k]
    zh = k == "zh"
    btns, panels = [], []
    for i, l in enumerate(LURES):
        lid = l[0]
        eaters = [s for s in SPECIES if lid in s[5]]
        depth = (t["surface"] if l[3] == "surface" else f"{l[3]} m")
        btns.append(f'<button type="button" class="lure-btn" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="lp-{lid}" id="lb-{lid}" data-lure="{lid}">{lure_svg(lid)}<span>{html.escape(lure_name(lid, k, True))}</span></button>')
        eat_html = "".join(f'<li><a href="{fish_url(k, x[0])}">{fish_img(x[0])}<span>{html.escape(sp_name(x[0], k))}</span></a></li>' for x in eaters[:6])
        panels.append(f'''
        <div class="lure-panel" role="tabpanel" id="lp-{lid}" aria-labelledby="lb-{lid}"{'' if i == 0 else ' hidden'}>
          {retrieve_svg(lid, k)}
          <div class="lure-notes">
            <div><h3><a href="{lure_url(k, lid)}">{html.escape(lure_name(lid, k))}</a></h3><p class="how">{phr(html.escape(l[7] if zh else l[6]), True)}</p>
            <p class="facts">{t["weight"]} {l[2]:g}&nbsp;g{"，" if zh else ", "}{t["depth"].lower()} {depth}</p></div>
            {f'<div class="eats"><h4>{t["eats"]}</h4><ul>{eat_html}</ul></div>' if eaters else ''}
          </div>
        </div>''')
    return f'''<div class="tacklebox">
          <div class="lure-grid" role="tablist" aria-label="{t["lure_title"]}">{"".join(btns)}</div>
          {"".join(panels)}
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
          <a class="fish-media" href="{fish_url(k, sid)}" tabindex="-1" aria-hidden="true">{fish_img(sid)}</a>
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
          <img src="/assets/art/water/{sid}.webp" width="1300" height="800" loading="lazy" decoding="async" alt="{html.escape(zhn if zh else en)}" />
          <span class="lv">Lv {lvl}</span>
          <div class="spot-body">
            <h3>{html.escape(zhn if zh else en)}</h3>
            <p>{phr(html.escape(note_zh if zh else note_en))}</p>
            <p class="fishes">{html.escape(names)}</p>
          </div>
        </a>'''


def play_block(k):
    t = T[k]
    play = "".join(f'<li><h3>{a}</h3><p>{phr(b, True)}</p></li>' for a, b in t["play"])
    return f'''<ol class="play-list">{play}</ol>
        <div class="promo"><h3>{t["ch_title"]}</h3><p>{phr(t["ch_text"], True)}</p></div>'''


# ---------------------------------------------------------------- pages

def page_home(k):
    t = T[k]
    zh = k == "zh"
    app_ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": t["brand"], "alternateName": "Lunkercast" if zh else "一竿巨物",
              "description": t["desc"], "url": SITE + url(k), "image": SITE + "/assets/img/icon.jpg", "inLanguage": t["lang"],
              "gamePlatform": "iOS", "applicationCategory": "GameApplication", "operatingSystem": "iOS 18",
              "genre": ["Simulation", "Sports", "Fishing"]}
    body = home.sections(k, sys.modules[__name__])
    return layout(k, "", t["title"], t["desc"], body, home=True,
                  scripts=("hero.js", "game-data.js", "forecast.js", "app.js"), jsonld=app_ld)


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
          {fish_img(sid, "fish-hero", name, lazy=False)}
          <div>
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
      <img src="/assets/art/water/{sid}.webp" width="1300" height="800" alt="" />
      <div class="wrap">
        <h1>{html.escape(name)}</h1>
        <p class="lead-text">{phr(html.escape(note))}</p>
        <p class="facts">{home.H[k]["lv"]} {lvl}</p>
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
        <h2>{u["waterLures"]}</h2>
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
