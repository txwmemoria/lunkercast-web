"""The home page's words and sections, in both languages."""
import html

from art import FISH as FISH_ART, MEDALS, pack
from data import GAME, LURES, REGIONS, SPECIES, SPOTS

H = {
    "en": {
        "h1": "Something big is behind your lure.",
        "lede": "Lunkercast is a lure fishing game for iPhone. Work the lure, set the hook, and land the fish yourself.",
        "see": "See how it plays", "soon": "Coming to the App Store",
        "alt": "Under water: a large tarpon follows a small blue lure.",
        "hint": "Move the lure, then hold it still.", "bite": "It took the lure.", "off": "It got away. Here comes another cast.",
        "play": "One fish, start to finish",
        "steps": [("night", "Cast", "Put the yellow ring where you think the fish is, then flick up.", "Casting at night toward the lamps on the dock"),
                  ("work", "Work the lure", "Turn the reel by hand. The sonar at the top right shows what is down there.", "Turning the reel beside a clear reservoir"),
                  ("fight", "Fight", "Give line when it runs, wind when it goes slack. Keep the ring green.", "The rod bends with a fish on in a river"),
                  ("catch", "Weigh it, let it go", "Weight, length, a photo if you like. Then it swims off.", "A largemouth bass on the scale with its catch card")],
        "lures": "Nine lures, nine ways through the water", "lures_p": "Pick one and watch its path.",
        "bite_t": "What the fish are doing right now", "bite_p": "The game and this page read the same clock. Open the game now and the bite is just like this.",
        "day": "Same rocks, another day", "day_p": "Weather, season and tide run on the real clock. The fish notice, and so does the light.",
        "day_s": [("dawn", "Dawn"), ("noon", "Noon"), ("storm", "Storm"), ("dusk", "Dusk"), ("night", "Night")], "day_l": "Time and weather",
        "size": "All 52 fish, drawn to one scale", "size_p": "Each at the longest it grows in the game. The phone is to scale too.",
        "phone": "iPhone, 6.3 in", "prev": "Back", "next": "More fish", "strip": "Fish by size",
        "water": "Fifty places to stand", "water_p": "Pick a name to see the water.", "go": "About this water", "fishes": "Fish here", "lv": "Opens at level",
        "medal": f"{MEDALS} medals", "medal_p": "For every species, water and lure, for rain and full moons, for all 24 Chinese solar terms, and for the legend that lives in each water.",
        "medal_alt": "A wall of round, shield-shaped and hexagonal enamel medals from the game",
        "duel": "Fifteen minutes against a friend", "duel_p": "Send a code. You both get the same water, weather and fish. The biggest one wins. No sign-up.",
        "you": "You", "friend": "Friend", "sample": "Example",
        "end": "Coming to the App Store", "end_p": "For iPhone with iOS 18 or later. Plays offline, shows no ads, and keeps your progress in your own iCloud.",
        "end_a": "Read the help page", "end_b": "Today’s bite",
    },
    "zh": {
        "h1": "大鱼就跟在<br />你的饵后面。",
        "lede": "《一竿巨物》是一款 iPhone 路亚钓鱼游戏。操饵、刺鱼、遛鱼，都由你亲手来。",
        "see": "看看怎么玩", "soon": "即将上架 App Store",
        "alt": "水下，一条大海鲢正跟着一只蓝色小米诺。",
        "hint": "动一动饵，再停一下。", "bite": "咬钩了！", "off": "跑掉了，再抛一竿。",
        "play": "从抛竿到放流",
        "steps": [("night", "抛竿", "把黄圈放到你觉得有鱼的地方，向上一甩。", "夜里朝码头灯下抛竿"),
                  ("work", "操饵", "用手转渔轮，看右上角的探鱼器，找鱼在哪。", "在清澈的水库边转动渔轮"),
                  ("fight", "遛鱼", "鱼冲就放线，线松就收，让圆环留在绿色。", "河里中鱼，竿子弯了下去"),
                  ("catch", "称重放流", "称重、量长，想拍照就拍一张，再放它回去。", "一条大口黑鲈挂在秤上，旁边是渔获卡")],
        "lures": "9 种饵，在水里各走各的", "lures_p": "选一个，看它怎么走。",
        "bite_t": "鱼现在开不开口", "bite_p": "这里和游戏看的是同一个时钟。现在打开游戏，鱼口就是这样。",
        "day": "同一片礁石，换个天气", "day_p": "天气、季节和潮水按真实时间走。光线变了，鱼也会跟着变。",
        "day_s": [("dawn", "清晨"), ("noon", "正午"), ("storm", "暴雨"), ("dusk", "黄昏"), ("night", "夜里")], "day_l": "时间和天气",
        "size": "52 种鱼，按同一比例画", "size_p": "每条都是它在游戏里能长到的最大尺寸，旁边的手机也一样按比例。",
        "phone": "iPhone，16 cm", "prev": "往回看", "next": "看更多鱼", "strip": "按大小排列的鱼",
        "water": "50 个钓点，挑一处站下", "water_p": "点一个名字，看看那片水。", "go": "看这个钓点", "fishes": "这里的鱼", "lv": "解锁等级",
        "medal": f"{MEDALS} 枚勋章", "medal_p": "每种鱼、每个钓点、每种饵都有。下雨、满月、二十四节气也有。每片水里还住着一条传说鱼，钓到它另有一枚。",
        "medal_alt": "游戏里的珐琅勋章排成一面墙，有圆形、盾形和六边形",
        "duel": "和朋友比 15 分钟", "duel_p": "发一串挑战码，两人在同一片水、同样的天气和鱼群里开钓，谁的鱼大谁赢。不用注册。",
        "you": "你", "friend": "朋友", "sample": "示例",
        "end": "即将上架 App Store", "end_p": "需要 iPhone 和 iOS 18 或更新的系统。离线就能玩，没有广告，进度保存在你自己的 iCloud。",
        "end_a": "看帮助", "end_b": "看今日鱼情",
    },
}


def sections(k, b):
    """`b` is build.py's module: names, links and shared blocks."""
    h, zh = H[k], k == "zh"
    e = html.escape
    phr = b.phr
    v = b.VER
    lang = k

    hero = f'''    <section class="hero">
      <picture><source media="(max-width: 760px)" srcset="/assets/art/hero-tall.webp" /><img class="hero-still" src="/assets/art/hero-wide.webp" width="1600" height="1000" alt="{e(h["alt"])}" fetchpriority="high" /></picture>
      <canvas data-fish="/assets/art/fish/tarpon.webp" data-lure="/assets/art/lures/minnow.webp" aria-hidden="true"></canvas>
      <div class="wrap hero-in">
        <h1>{h["h1"]}</h1>
        <p class="lede">{phr(h["lede"], True)}</p>
        <p class="acts"><a class="btn" href="#play">{h["see"]}</a><span class="soon">{h["soon"]}</span></p>
      </div>
      <p class="hero-note" aria-hidden="true" data-hint="{e(h["hint"])}" data-bite="{e(h["bite"])}" data-off="{e(h["off"])}">{h["hint"]}</p>
    </section>'''

    rows = "".join(f'''
            <li><button type="button" data-shot="{key}" aria-pressed="{"true" if i == 0 else "false"}"><b>{name}</b><span>{phr(text, True)}</span></button></li>'''
                   for i, (key, name, text, _) in enumerate(h["steps"]))
    shots = "".join(f'<img src="/assets/art/phone/{key}-{lang}.webp" width="760" height="1543" alt="{e(alt)}" data-shot="{key}"{"" if i == 0 else " hidden"} loading="lazy" decoding="async" />'
                    for i, (key, _, _, alt) in enumerate(h["steps"]))
    play = f'''
    <section id="play" class="play">
      <div class="wrap play-in">
        <div class="play-say">
          <h2>{h["play"]}</h2>
          <ol class="moves">{rows}
          </ol>
        </div>
        <div class="phone">{shots}</div>
      </div>
    </section>'''

    lures = f'''
    <section class="lures">
      <div class="wrap">
        {b.sec_head("", h["lures"], h["lures_p"])}
        {b.lure_box(k)}
      </div>
    </section>'''

    bite = f'''
    <section id="forecast" class="forecast">
      <div class="wrap">
        {b.sec_head("", h["bite_t"], h["bite_p"], link=(b.url(k, "bite/"), b.U[k]["fullBite"]))}
        {b.forecast_block(k)}
      </div>
    </section>'''

    skies = "".join(f'<img src="/assets/art/jetty/{key}.webp" width="1398" height="960" alt="" loading="lazy" decoding="async"{"" if i else " class=on"} />' for i, (key, _) in enumerate(h["day_s"]))
    marks = "".join(f'<button type="button" data-at="{i}">{name}</button>' for i, (_, name) in enumerate(h["day_s"]))
    day = f'''
    <section class="day">
      <div class="skies">{skies}</div>
      <div class="wrap day-in">
        <div><h2>{phr(h["day"])}</h2><p>{h["day_p"]}</p></div>
        <div class="dial"><input type="range" min="0" max="4" step="0.01" value="0" aria-label="{h["day_l"]}" data-names="{"|".join(n for _, n in h["day_s"])}" /><div class="marks">{marks}</div></div>
      </div>
    </section>'''

    placed, length = pack()
    items = "".join(f'''
          <li style="--x:{x:g};--y:{y};--w:{cm}"><a href="{b.fish_url(k, fid)}"><img src="/assets/art/fish/{fid}.webp" width="{FISH_ART[fid]["w"]}" height="{FISH_ART[fid]["h"]}" alt="" loading="lazy" decoding="async" /><span><b>{e(b.sp_name(fid, k))}</b> {cm if zh else f"{cm / 2.54:.0f}"}&nbsp;{"cm" if zh else "in"}</span></a></li>'''
                    for fid, x, y, cm, _ in placed)
    size = f'''
    <section class="size">
      <div class="wrap size-head">
        {b.sec_head("", h["size"], h["size_p"], link=(b.url(k, "fish/"), b.U[k]["allFish"]))}
      </div>
      <div class="strip-box" tabindex="0" role="region" aria-label="{h["strip"]}">
        <ul class="shoal" style="--long:{length:g}">
          <li class="ruler" style="--x:0;--y:0;--w:8"><img src="/assets/art/phone/work-{lang}.webp" width="760" height="1543" alt="" loading="lazy" /><span>{h["phone"]}</span></li>{items}
        </ul>
      </div>
      <div class="wrap turn"><button type="button" data-turn="-1">{h["prev"]}</button><button type="button" data-turn="1">{h["next"]}</button></div>
    </section>'''

    first = "toriiLake"
    note = {s[0]: (s[6] if zh else s[5]) for s in SPOTS}
    level = {s[0]: s[1] for s in SPOTS}
    kinds = {s[0]: s[2] for s in SPOTS}
    name = 2 if zh else 1
    short = {s["id"]: s["short"][1 if zh else 0] for s in GAME["spots"]}
    groups = "".join(f'''
          <div><h3>{e(r[name])}</h3><p>{"".join(f'<button type="button" data-water="{s}" aria-pressed="{"true" if s == first else "false"}" data-name="{e(b.spot_name(s, k))}" data-note="{e(note[s])}" data-fish="{e(b.joinlist([b.sp_name(f, k) for f in kinds[s]], k))}" data-level="{level[s]}" data-href="{b.water_url(k, s)}">{e(short[s])}</button>' for s in r[3])}</p></div>''' for r in REGIONS)
    water = f'''
    <section class="water">
      <figure>
        <img class="water-pic" src="/assets/art/water/{first}.webp" width="1300" height="800" alt="{e(b.spot_name(first, k))}" loading="lazy" decoding="async" />
        <figcaption class="wrap" aria-live="polite">
          <h2>{phr(h["water"])}</h2>
          <div class="water-card"><h3>{e(b.spot_name(first, k))}</h3><p class="w-note">{e(note[first])}</p>
            <p class="w-fish"><b>{h["fishes"]}</b> <span>{e(b.joinlist([b.sp_name(f, k) for f in kinds[first]], k))}</span></p>
            <p><a href="{b.water_url(k, first)}">{h["go"]}</a></p></div>
        </figcaption>
      </figure>
      <div class="wrap"><div class="names">{groups}
      </div></div>
    </section>'''

    cells = "".join(f'<i style="--c:{i % 31};--r:{i // 31}"></i>' for i in range(MEDALS))
    medal = f'''
    <section class="medals">
      <div class="wrap medals-in"><h2>{h["medal"]}</h2><p>{h["medal_p"]}</p></div>
      <div class="rack" role="img" aria-label="{e(h["medal_alt"])}">{cells}</div>
    </section>'''

    def lane(who, fid, cm, best):
        a = FISH_ART[fid]
        return f'<li class="{"won" if best else ""}" style="--w:{cm}"><img src="/assets/art/fish/{fid}.webp" width="{a["w"]}" height="{a["h"]}" alt="" loading="lazy" /><span><b>{who}</b> {b.sp_name(fid, k)}{"，" if zh else ", "}{f"{cm} cm" if zh else f"{cm / 2.54:.0f} in"}</span></li>'
    duel = f'''
    <section class="duel">
      <div class="wrap duel-in">
        <div><h2>{phr(h["duel"])}</h2><p>{h["duel_p"]}</p></div>
        <figure><ul>{lane(h["you"], "giantTrevally", 98, True)}{lane(h["friend"], "mangroveJack", 61, False)}</ul><figcaption>{h["sample"]}</figcaption></figure>
      </div>
    </section>'''

    end = f'''
    <section class="end">
      <div class="wrap end-in">
        <img src="/assets/img/icon.jpg" width="112" height="112" alt="" loading="lazy" />
        <div><h2>{h["end"]}</h2><p>{h["end_p"]}</p>
        <p class="acts"><a class="btn" href="{b.url(k, "bite/")}">{h["end_b"]}</a><a class="quiet" href="{b.url(k, "help/")}">{h["end_a"]}</a></p></div>
      </div>
    </section>'''
    return hero + play + lures + bite + day + size + water + medal + duel + end
