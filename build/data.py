# Content for the home pages, in English and Simplified Chinese.
# Game facts (sizes, lures, unlock levels, names) are copied from the game's catalogs and strings; keep them in step.

import json
import os
import re

# Waters and fish come from the game itself: build/import_game.py writes game.json.
GAME = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "game.json")))


def lead(text, limit):
    """The first sentences of a description, up to about `limit` characters (always at least one)."""
    out = ""
    for part in re.findall(r"[^.!?。！？]+[.!?。！？]+\s*", text) or [text]:
        if out and len(out) + len(part) > limit:
            break
        out += part
    return out.strip()


# id, unlock level, species ids, en name, zh name, en note, zh note
SPOTS = [(s["id"], s["level"], s["species"], *s["name"], lead(s["desc"][0], 120), lead(s["desc"][1], 44)) for s in GAME["spots"]]
SPOT_TEXT = {s["id"]: s["desc"] for s in GAME["spots"]}
REGIONS = [(r["id"], *r["name"], [s["id"] for s in GAME["spots"] if s["region"] == r["id"]]) for r in GAME["regions"]]
# id, en, zh, scientific name, medal weights (kg), best lures
SPECIES = [(f["id"], *f["name"], f["latin"], f["medals"], f["lures"]) for f in GAME["species"]]

# id, unlock level, weight g, depth m, en name, zh name, en how, zh how, en short, zh short
LURES = [
    ("spinner", 1, 10.5, "0.2–2.8", "Inline Spinner #3", "3号旋转亮片饵", "Count down, then a steady retrieve to hold the depth.", "读秒控层，匀速收线保持泳层。", "Spinner", "亮片"),
    ("minnow", 2, 9, "0.4–1.4", "Suspending Minnow", "悬浮米诺", "Crank down to 1.2 m, twitch twice, pause for the strike.", "收线潜至 1.2 米，抽两下停一下等咬口。", "Minnow", "米诺"),
    ("softPlasticTexas", 4, 12, "0.8–3.9", "Texas-Rig Soft Plastic", "德州钓组软虫", "Let it hit bottom, then hop it slowly over cover.", "沉底后跳一下停一下，不怕挂草。", "Soft plastic", "软虫"),
    ("popper", 5, 11, "surface", "Popper", "波爬", "Pop it on open water, wait for the rings to fade. Best at dawn and dusk.", "在明水面一抽一停，等水纹散开。清晨和傍晚最好用。", "Popper", "波爬"),
    ("frog", 6, 14, "surface", "Hollow-Body Frog", "雷蛙", "Hop it across the pads; wait a beat after the blow-up.", "点一下跳一步，能过荷叶；炸水后等一拍再刺鱼。", "Frog", "雷蛙"),
    ("crankbait", 7, 12, "0.4–2.4", "Square-Bill Crankbait", "方唇摇滚饵", "Wind steadily to dive it. Bump it off rocks; if it hangs, stop and let it float free.", "匀速收线让它下潜，碰石头弹开时最容易咬口；挂住了就停手，让它浮出来。", "Crankbait", "摇滚饵"),
    ("glowSpoon", 8, 14, "0.5–5.0", "Glow Casting Spoon", "夜光匙形亮片", "Let it sink, lift the rod, let it flutter down. Fish take it on the fall.", "先沉下去，抬竿后让它飘落。鱼多在下落时咬。", "Glow spoon", "夜光匙"),
    ("footballJig", 9, 14, "0.9–5.0", "Football Jig", "橡胶铅头钩", "Drag it slowly, hop it; bites come on the fall.", "贴底慢拖，轻跳一下，咬口多在下落时。", "Football jig", "铅头钩"),
    ("dropShot", 11, 7, "1.0–5.5", "Drop Shot", "倒吊钓组", "Keep it still on the bottom and shake the tip. Sweep on a tick.", "铅坠贴底原地不动，轻抖竿尖。感到轻顿立刻扬竿。", "Drop shot", "倒吊"),
]

# Real catches from the game (catch cards). image, species, kg, cm, lure, spot, tier, extra badge
CATCHES = [
    ("catch-legendCatch.jpg", "legend", 4.10, 64, "crankbait", "riverBend", "diamond", "legend"),
    ("catch-bass.jpg", "largemouthBass", 2.45, 53, "spinner", "reservoirBay", "silver", None),
    ("catch-pike.jpg", "northernPike", 5.20, 87, "spinner", "reservoirBay", "silver", None),
    ("catch-catchGolden.jpg", "largemouthBass", 3.15, 61, "spinner", "reservoirBay", "gold", "golden"),
    ("catch-barbCatch.jpg", "bandedStreamBarb", 0.235, 25, "minnow", "mountainStream", "gold", None),
]

T = {
    "en": {
        "lang": "en", "path": "/", "other": "/zh/", "otherLabel": "中文", "otherLang": "zh-Hans", "otherKey": "zh",
        "title": "Lunkercast — Bass lure fishing for iPhone",
        "desc": "A lure fishing game for iPhone. Every lure has its own retrieve, the weather and tide follow the real clock, and you land every fish yourself.",
        "brand": "Lunkercast",
        "nav": [("forecast", "Bite"), ("lures", "Lures"), ("species", "Fish"), ("spots", "Waters"), ("support", "Help")],
        "kicker": "Bass lure fishing for iPhone",
        "h1": "Pick the lure.<br>Read the water.<br>Land it yourself.",
        "lede": "Every lure is fished its own way, the weather, season and tide run on the real clock, and when a fish hits, the fight is in your hands.",
        "badges": ["Coming to the App Store", "Plays offline", "No ads", "iOS 18+"],
        "cta": "Not on the App Store yet", "cta2": "Today’s bite ↓",
        "f_label": "01 · Live Telemetry", "f_title": "Today’s bite", "f_sub": "Live, from the same clock the game uses: open the game right now and the fish behave exactly like this.",
        "wall_label": "02 · Catch Log", "wall_title": "Fresh off the water", "wall_sub": "Real catches from the game, weighed and measured.",
        "lure_label": "03 · Tackle Box", "lure_title": "The tackle box", "lure_sub": "Nine lures, nine ways to fish them. Tap one to see how it swims.",
        "species_label": "04 · Field Guide", "species_title": "The fish", "species_sub": "Fifty-two species, each with its own habits. Weigh in above a line to earn its medal.",
        "spots_label": "05 · Fifty Waters", "spots_title": "The waters", "spots_sub": "Fifty waters in ten parts of the world, three stations each. New water unlocks as you level up.",
        "play_label": "06 · On The Water", "play_title": "How it plays", "play_sub": "Cast, read the retrieve, set the hook, and work the drag.",
        "help_label": "07 · Support", "help_title": "Help", "help_sub": "Quick answers for iCloud backup, audio, battery and friend challenges.",
        "play": [("Cast", "Turn the phone or drag to put the yellow ring on your spot, then flick up."),
                 ("Work the lure", "Turn the reel. Each lure has its own rhythm; the game shows you the first time."),
                 ("Set the hook", "Tap when it bites. With the frog, wait until the fish has it."),
                 ("Fight", "Keep the tension in the green. Give line when it runs, wind when it goes slack.")],
        "ch_title": "Challenge a friend", "ch_text": "Send a code. You both fish the same water, weather and fish for 15 minutes; biggest catch wins. No account, no server.",
        "faq": [("Backup and new phones", "Your level, catches and medals are saved to your iCloud by themselves. On a new iPhone or iPad, use the same Apple Account and they come back. Two devices are merged, so nothing is lost. The switch is in Settings → iCloud. If you would rather keep a file of your own, pick a folder under Settings → Backup."),
                ("No sound?", "The game follows the silent switch. Settings has an option to play sound anyway."),
                ("Phone getting warm?", "Turn on Battery Saver in the game’s Settings, or the iPhone’s Low Power Mode."),
                ("Line keeps breaking?", "Loosen the drag a notch, or pick a stronger line in the tackle box."),
                ("A friend sent a challenge link", "Open it on your iPhone and copy the code. In the game: Settings → Friend Challenge → Enter challenge code."),
                ("Contact", "Write to <a href=\"mailto:contact@lunkercast.com\">contact@lunkercast.com</a>, or send a direct message to <a href=\"https://x.com/oom_dev\" target=\"_blank\" rel=\"noopener\">@oom_dev</a> on X. Include your iPhone model, iOS version and the game version (bottom of Settings).")],
        "tiers": ["Bronze", "Silver", "Gold", "Diamond"], "tier_key": {"bronze": "Bronze", "silver": "Silver", "gold": "Gold", "diamond": "Diamond"},
        "legend": "Legend", "golden": "Golden", "legendName": "Bronze Back",
        "best": "Best on", "where": "Where", "unlock": "Lv", "weight": "Weight", "depth": "Depth", "surface": "surface", "eats": "Fish that love it",
        "privacy": "Privacy", "made": "Made by SDK Pods",
        "weightFmt": "en",
    },
    "zh": {
        "lang": "zh-Hans", "path": "/zh/", "other": "/", "otherLabel": "EN", "otherLang": "en", "otherKey": "en",
        "title": "一竿巨物 — iPhone 路亚钓鱼游戏",
        "desc": "一竿巨物是一款 iPhone 路亚钓鱼游戏。每种饵打法不同，天气、季节和潮水按真实时间走，每条鱼都要你自己遛上来。",
        "brand": "一竿巨物",
        "nav": [("forecast", "鱼情"), ("lures", "饵盒"), ("species", "图鉴"), ("spots", "钓点"), ("support", "帮助")],
        "kicker": "iPhone 路亚钓鱼游戏 · Lunkercast",
        "h1": "选对饵，<br>读懂水，<br>亲手遛上来。",
        "lede": "每种饵都有自己的手法；天气、季节和潮水按真实时间走；中鱼之后，竿子、鱼线和卸力全在你手里。",
        "badges": ["即将上架 App Store", "离线可玩", "无广告", "iOS 18 及以上"],
        "cta": "还没有上架", "cta2": "看今日鱼情 ↓",
        "f_label": "01 · 实时鱼情", "f_title": "今日鱼情", "f_sub": "实时计算，和游戏用的是同一个时钟：现在打开游戏，鱼口就是这样。",
        "wall_label": "02 · 渔获墙", "wall_title": "刚出水", "wall_sub": "游戏里真实的渔获，称过、量过。",
        "lure_label": "03 · 拟饵图鉴", "lure_title": "饵盒", "lure_sub": "9 种饵，9 种手法。点一个看它在水里怎么走。",
        "species_label": "04 · 鱼种档案", "species_title": "鱼种图鉴", "species_sub": "52 种鱼，各有脾气。超过对应重量就拿到那一档勋章。",
        "spots_label": "05 · 五十个钓点", "spots_title": "钓点", "spots_sub": "世界 10 个地区、50 个钓点，每个 3 个钓位。等级越高，开放的水越多。",
        "play_label": "06 · 上手指南", "play_title": "怎么玩", "play_sub": "抛竿、操饵、刺鱼、控线遛鱼，全程自己拿捏。",
        "help_label": "07 · 常见问题", "help_title": "帮助", "help_sub": "关于云盘备份、声音、省电和好友挑战的说明。",
        "play": [("抛竿", "转动手机或拖动，把黄色落点圈放到想钓的位置，向上一甩。"),
                 ("操饵", "转动渔轮收线。每种饵节奏不同，第一次用时会教你。"),
                 ("刺鱼", "咬口时点一下。用雷蛙要等鱼吞稳。"),
                 ("遛鱼", "让张力留在绿区。鱼冲就松，线松就收。")],
        "ch_title": "和朋友比一场", "ch_text": "发一串挑战码，两人在同一片水、同样的天气和鱼群里各钓 15 分钟，比谁的鱼最大。不用注册，不用服务器。",
        "faq": [("备份和换手机", "等级、渔获和勋章会自动保存到你的 iCloud。换新 iPhone 或 iPad 时，登录同一个 Apple 账户就会恢复。两台设备一起玩，记录会合并，不会丢。开关在“设置 → iCloud”。想自己留一份文件，可以在“设置 → 进度备份”里选一个文件夹。"),
                ("没有声音？", "游戏默认遵循静音开关。可以在设置里打开“忽略静音开关播放声音”。"),
                ("手机发热？", "在游戏设置里打开“省电画质”，或打开 iPhone 的低电量模式。"),
                ("总是断线？", "把卸力调松一格，或在钓具盒里换更结实的线。"),
                ("朋友发来挑战链接", "在 iPhone 上打开链接，复制挑战码，然后在游戏里打开“设置 → 好友挑战 → 输入挑战码”。"),
                ("联系我们", "发邮件到 <a href=\"mailto:contact@lunkercast.com\">contact@lunkercast.com</a>，或在 X 上给 <a href=\"https://x.com/oom_dev\" target=\"_blank\" rel=\"noopener\">@oom_dev</a> 发私信。请写上手机型号、系统版本和游戏版本（在设置最下方）。")],
        "tiers": ["铜", "银", "金", "钻"], "tier_key": {"bronze": "铜", "silver": "银", "gold": "金", "diamond": "钻"},
        "legend": "传说鱼", "golden": "金色变异", "legendName": "铜甲",
        "best": "最爱", "where": "钓点", "unlock": "Lv", "weight": "重量", "depth": "泳层", "surface": "水面", "eats": "爱吃它的鱼",
        "privacy": "隐私政策", "made": "SDK Pods 出品",
        "weightFmt": "zh",
    },
}

FISH_DESC = {f["id"]: f["desc"] for f in GAME["species"]}
# Comfortable water temperature, °C.
COMFORT = {f["id"]: f["comfort"] for f in GAME["species"]}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("’", "").replace("'", "")).strip("-")


# Addresses that were out before the names came from the game keep their old form.
SLUG_FISH = {
    "largemouthBass": "largemouth-bass", "smallmouthBass": "smallmouth-bass", "northernPike": "northern-pike",
    "redDrum": "red-drum", "stripedBass": "striped-bass", "walleye": "walleye", "channelCatfish": "channel-catfish",
    "rainbowTrout": "rainbow-trout", "snakehead": "snakehead", "topmouthCulter": "topmouth-culter", "bluegill": "bluegill",
    "chineseHookSnout": "hooksnout-carp", "bandedStreamBarb": "banded-stream-barb",
}
SLUG_LURE = {
    "spinner": "spinner", "minnow": "minnow", "softPlasticTexas": "texas-rig", "popper": "popper", "frog": "frog",
    "crankbait": "crankbait", "glowSpoon": "glow-spoon", "footballJig": "football-jig", "dropShot": "drop-shot",
}
SLUG_SPOT = {
    "reservoirBay": "reservoir-bay", "mountainStream": "mountain-stream", "weedPond": "lotus-pond",
    "riverBend": "river-bend", "nightDock": "night-dock", "rockyJetty": "inlet-jetty",
}
for _f in GAME["species"]:
    SLUG_FISH.setdefault(_f["id"], slug(_f["name"][0]))
for _s in GAME["spots"]:
    SLUG_SPOT.setdefault(_s["id"], slug(_s["name"][0]))
