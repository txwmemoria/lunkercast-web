# Content for the home pages, in English and Simplified Chinese.
# Game facts (sizes, lures, unlock levels, names) are copied from the game's catalogs and strings; keep them in step.

SPOTS = [
    # id, image, unlock level, species ids, en name, zh name, en note, zh note
    ("reservoirBay", 1, ["largemouthBass", "northernPike", "topmouthCulter", "bluegill"],
     "Morning Reservoir Bay", "清晨水库湾",
     "Weed edges, a sunken log and a drop-off. Where everyone starts.", "草边、倒木和陡坡，人人从这里起步。"),
    ("mountainStream", 3, ["chineseHookSnout", "bandedStreamBarb"],
     "Mountain Stream", "山溪",
     "Clear riffles and pools. Small fish, light tackle, quick bites.", "清澈的急流和深潭，鱼小手轻，口快。"),
    ("weedPond", 6, ["snakehead", "largemouthBass"],
     "Lotus Weed Pond", "草塘荷塘",
     "Frog over the pads, and a snakehead that explodes under them.", "雷蛙走荷叶，黑鱼在叶下炸水。"),
    ("riverBend", 7, ["smallmouthBass", "rainbowTrout"],
     "Big Rock River Bend", "大石河湾",
     "Current seams and boulders. Bounce a crankbait off the rocks.", "流水夹缝和大石头，摇滚饵碰石最灵。"),
    ("nightDock", 9, ["walleye", "channelCatfish"],
     "Night Dock", "夜钓码头",
     "Dock lights pull in baitfish. A glow spoon on the fall.", "码头灯引来小鱼，夜光匙下落时咬口。"),
    ("rockyJetty", 10, ["redDrum", "stripedBass"],
     "Inlet Jetty", "入海口石堤",
     "Granite rocks and a real tide. Fish the moving water.", "花岗岩堤和真实潮汐，流水才是好时候。"),
]

# id: (en, zh, sci) — sizes from SpeciesCatalog trophy thresholds (kg), best lures from lurePreferences.
SPECIES = [
    ("largemouthBass", "Largemouth Bass", "大口黑鲈", "Micropterus salmoides", [0.8, 1.5, 2.5, 3.6], ["softPlasticTexas", "footballJig", "minnow"]),
    ("smallmouthBass", "Smallmouth Bass", "小口黑鲈", "Micropterus dolomieu", [0.7, 1.2, 2.0, 2.8], ["crankbait", "footballJig", "dropShot"]),
    ("northernPike", "Northern Pike", "白斑狗鱼", "Esox lucius", [2.0, 3.8, 6.5, 10.0], ["spinner", "minnow", "crankbait"]),
    ("redDrum", "Red Drum", "美国红鱼", "Sciaenops ocellatus", [2.5, 4.5, 8.0, 12.0], ["softPlasticTexas", "footballJig", "spinner"]),
    ("stripedBass", "Striped Bass", "条纹鲈", "Morone saxatilis", [2.0, 4.0, 7.0, 11.0], ["minnow", "popper", "dropShot"]),
    ("walleye", "Walleye", "白眼鱼", "Sander vitreus", [1.0, 1.8, 3.0, 4.5], ["glowSpoon", "minnow", "dropShot"]),
    ("channelCatfish", "Channel Catfish", "斑点叉尾鮰", "Ictalurus punctatus", [2.0, 3.5, 6.0, 8.5], ["softPlasticTexas", "footballJig", "glowSpoon"]),
    ("rainbowTrout", "Rainbow Trout", "虹鳟", "Oncorhynchus mykiss", [0.6, 1.1, 2.0, 3.0], ["spinner", "minnow", "dropShot"]),
    ("snakehead", "Northern Snakehead", "黑鱼", "Channa argus", [1.5, 2.8, 4.5, 6.5], ["frog", "softPlasticTexas", "popper"]),
    ("topmouthCulter", "Topmouth Culter", "翘嘴", "Culter alburnus", [0.8, 1.8, 3.5, 4.5], ["minnow", "glowSpoon", "popper"]),
    ("bluegill", "Bluegill", "蓝鳃太阳鱼", "Lepomis macrochirus", [0.18, 0.30, 0.45, 0.62], ["softPlasticTexas", "popper", "dropShot"]),
    ("chineseHookSnout", "Chinese Hooksnout Carp", "马口", "Opsariichthys bidens", [0.07, 0.12, 0.17, 0.22], ["spinner", "minnow", "glowSpoon"]),
    ("bandedStreamBarb", "Banded Stream Barb", "溪石斑", "Onychostoma barbatulum", [0.08, 0.14, 0.21, 0.27], ["softPlasticTexas", "minnow", "spinner"]),
]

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
        "species_label": "04 · Field Guide", "species_title": "The fish", "species_sub": "Thirteen species, each with its own habits. Weigh in above a line to earn its medal.",
        "spots_label": "05 · Six Waters", "spots_title": "The waters", "spots_sub": "Six spots, three stations each. New water unlocks as you level up.",
        "play_label": "06 · On The Water", "play_title": "How it plays", "play_sub": "Cast, read the retrieve, set the hook, and work the drag.",
        "help_label": "07 · Support", "help_title": "Help", "help_sub": "Quick answers for iCloud backup, audio, battery and friend challenges.",
        "play": [("Cast", "Turn the phone or drag to put the yellow ring on your spot, then flick up."),
                 ("Work the lure", "Turn the reel. Each lure has its own rhythm; the game shows you the first time."),
                 ("Set the hook", "Tap when it bites. With the frog, wait until the fish has it."),
                 ("Fight", "Keep the tension in the green. Give line when it runs, wind when it goes slack.")],
        "ch_title": "Challenge a friend", "ch_text": "Send a code. You both fish the same water, weather and fish for 15 minutes; biggest catch wins. No account, no server.",
        "faq": [("Backup and new phones", "Open Settings → Backup and pick a folder in iCloud Drive. Every catch is saved there by itself. On a new iPhone, pick the same folder and your level and catches come back. Two phones on one folder are merged."),
                ("No sound?", "The game follows the silent switch. Settings has an option to play sound anyway."),
                ("Phone getting warm?", "Turn on Battery Saver in the game’s Settings, or the iPhone’s Low Power Mode."),
                ("Line keeps breaking?", "Loosen the drag a notch, or pick a stronger line in the tackle box."),
                ("A friend sent a challenge link", "Open it on your iPhone and copy the code. In the game: Settings → Friend Challenge → Enter challenge code."),
                ("Contact", "Send a direct message to <a href=\"https://x.com/oom_dev\" target=\"_blank\" rel=\"noopener\">@oom_dev</a> on X with your iPhone model, iOS version and the game version (bottom of Settings).")],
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
        "species_label": "04 · 鱼种档案", "species_title": "鱼种图鉴", "species_sub": "13 种鱼，各有脾气。超过对应重量就拿到那一档勋章。",
        "spots_label": "05 · 六大水域", "spots_title": "钓点", "spots_sub": "6 个钓点，每个 3 个钓位。等级越高，开放的水越多。",
        "play_label": "06 · 上手指南", "play_title": "怎么玩", "play_sub": "抛竿、操饵、刺鱼、控线遛鱼，全程自己拿捏。",
        "help_label": "07 · 常见问题", "help_title": "帮助", "help_sub": "关于云盘备份、声音、省电和好友挑战的说明。",
        "play": [("抛竿", "转动手机或拖动，把黄色落点圈放到想钓的位置，向上一甩。"),
                 ("操饵", "转动渔轮收线。每种饵节奏不同，第一次用时会教你。"),
                 ("刺鱼", "咬口时点一下。用雷蛙要等鱼吞稳。"),
                 ("遛鱼", "让张力留在绿区。鱼冲就松，线松就收。")],
        "ch_title": "和朋友比一场", "ch_text": "发一串挑战码，两人在同一片水、同样的天气和鱼群里各钓 15 分钟，比谁的鱼最大。不用注册，不用服务器。",
        "faq": [("备份和换手机", "打开“设置 → 进度备份”，选一个 iCloud 云盘里的文件夹，之后每次渔获都会自动保存。换新手机选同一个文件夹，等级和渔获就回来了。两台手机选同一个文件夹，记录会合并。"),
                ("没有声音？", "游戏默认遵循静音开关。可以在设置里打开“忽略静音开关播放声音”。"),
                ("手机发热？", "在游戏设置里打开“省电画质”，或打开 iPhone 的低电量模式。"),
                ("总是断线？", "把卸力调松一格，或在钓具盒里换更结实的线。"),
                ("朋友发来挑战链接", "在 iPhone 上打开链接，复制挑战码，然后在游戏里打开“设置 → 好友挑战 → 输入挑战码”。"),
                ("联系我们", "在 X 上给 <a href=\"https://x.com/oom_dev\" target=\"_blank\" rel=\"noopener\">@oom_dev</a> 发私信，写上手机型号、系统版本和游戏版本（在设置最下方）。")],
        "tiers": ["铜", "银", "金", "钻"], "tier_key": {"bronze": "铜", "silver": "银", "gold": "金", "diamond": "钻"},
        "legend": "传说鱼", "golden": "金色变异", "legendName": "铜甲",
        "best": "最爱", "where": "钓点", "unlock": "Lv", "weight": "重量", "depth": "泳层", "surface": "水面", "eats": "爱吃它的鱼",
        "privacy": "隐私政策", "made": "SDK Pods 出品",
        "weightFmt": "zh",
    },
}

# In-game descriptions (Localizable.xcstrings, species.<id>.desc).
FISH_DESC = {
    'largemouthBass': ('Ambush predator holding tight to sunken timber, weed edges, and rocky drop-offs. Famous for explosive strikes and head-shaking jumps.', '常守在倒木、草边与陡坡结构的伏击型掠食鱼，咬口干脆凶猛，中鱼后爱跃出水面甩头洗鳃。'),
    'topmouthCulter': ('Sleek, silver open-water sprinter with an upturned jaw. Packs slash baitfish schools near the surface at dawn and dusk—soft mouth demands smooth drag.', '体型修长银白、下颌上翘的中上层游猎鱼，晨昏常成群追击小鱼炸水，偏爱快收亮片或米诺抽停，口薄需控好卸力。'),
    'chineseHookSnout': ('Feisty, vividly marked stream predator patrolling clear riffle tails and pool heads. Small in frame, but smacks ultralight spinners with surprising punch.', '栖息于山溪急流尾与清潭口的小型掠食鱼，体色艳丽、性情凶猛，微物亮片与小米诺常能引出利落咬口。'),
    'bandedStreamBarb': ('Boldly barred bottom dweller hugging cobble runs and boulder crevices in gin-clear mountain creeks. Dives straight for stone cover the moment it feels steel.', '体侧具鲜明黑斑的溪流底层鱼，喜贴底潜伏于乱石缝与砾石滩，中鱼后拼命向石缝深处钻。'),
    'snakehead': ('Heavy-bodied apex hunter lurking in warm lotus and duckweed pockets. Blasts topwater frogs through the mat—pause a beat so it commits before driving the hook home.', '潜伏于荷叶草洞的顶级伏击掠食者，常在水面炸水吞蛙，需停顿一秒等其吃实再大力刺鱼硬拔出草。'),
    'smallmouthBass': ('Bronze river bass with dark vertical bars and a red eye. Holds in the slack water behind boulders and darts out into the current. Pound for pound the hardest fighter in the river, and it jumps.', '古铜色的河鲈，身上有深色竖纹，眼睛发红。守在大石后的缓水里，冲进急流抢食。同样大小的鱼里它最能打，还爱跳水。'),
    'rainbowTrout': ('Silver trout with a pink stripe and black spots. Faces upstream in the current seams and riffle tails, waiting for food to drift by. Soft mouth, long runs and cartwheeling jumps.', '银色的鳟鱼，侧线一道粉红，背上满是黑点。在流线和浅滩尾头朝上游，等食物漂下来。嘴软，会长距离冲线，还会翻身跃出水面。'),
    'bluegill': ('Round, hand-sized sunfish with a dark ear flap and an orange chest. Small groups hang along the weed edge all day and peck at anything small. Circles hard on the line for its size.', '巴掌大的圆盘形太阳鱼，鳃盖后一块黑斑，胸口橙黄。三五成群整天待在草边，见到小东西就啄。个头不大，上钩后绕圈挣扎很有劲。'),
    'walleye': ('Olive-gold night hunter with big glassy eyes that see in the dark. Waits at the edge of the dock lights for baitfish to stray out of them. A light, sucking bite; it shakes its head but seldom jumps.', '橄榄金色的夜猎手，一对玻璃般的大眼睛在黑暗里也看得清。守在码头灯光的边缘，等小鱼游出光圈。咬口很轻，上钩后甩头，很少跳水。'),
    'channelCatfish': ('Slate-blue, spotted, whiskered, with a forked tail. Noses along the bottom under the dock at night, finding food by smell and touch. Takes slowly, then pulls hard and long for the pilings.', '青灰色身体带黑斑，长着胡须和叉形尾巴。夜里在码头下的湖底一路找食，靠嗅觉和触须。吃饵慢，吃实后会长时间猛冲向木桩。'),
    'northernPike': ('Long, green and flecked with pale spots, with a duck-bill jaw full of teeth. Lies still along the weed edge and takes a flashing spinner or spoon in one rush. Shakes its head hard and can bite through a thin line; fluorocarbon stands up to the teeth best.', '身体修长，绿底上布满浅色斑点，鸭嘴似的长嘴里满是利齿。静静伏在草边，见到闪光的亮片或匙片就猛冲一口咬住。上钩后甩头很凶，能咬断细线；碳线最耐咬。'),
    'redDrum': ('Copper-bronze with one black spot at the tail. Noses along the foot of the rocks for crabs and shrimp, and takes a soft plastic hopped on the bottom. Pulls long and steady and does not give up; the big ones are called bull reds.', '铜红色，尾柄上有一个黑斑。贴着堤脚找螃蟹和虾，爱吃沿底跳动的软饵。中鱼后长时间稳稳地往外拉，很难服输；大个体被叫作“公牛红鱼”。'),
    'stripedBass': ('Silver with seven or eight black stripes from head to tail. Hunts the rips where the tide pours past the rocks, best at dawn, dusk and at night. Smashes a popper in a blitz and runs hard for the rocks when hooked.', '银白色，从头到尾有七八道黑色纵纹。在潮水冲过石头的急流里猎食，清晨、傍晚和夜里最活跃。追鱼群时会猛砸波爬，中鱼后拼命往石头里钻。'),
}

# Comfortable water temperature, °C (SeasonModel.comfortRange).
COMFORT = {
    "largemouthBass": (18, 28), "smallmouthBass": (15, 24), "bluegill": (20, 29), "snakehead": (20, 30),
    "topmouthCulter": (16, 27), "channelCatfish": (20, 29), "chineseHookSnout": (14, 24), "bandedStreamBarb": (12, 22),
    "rainbowTrout": (8, 17), "walleye": (10, 20), "northernPike": (8, 19), "redDrum": (18, 30), "stripedBass": (11, 22),
}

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

