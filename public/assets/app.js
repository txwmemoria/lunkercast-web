(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- Reduced motion: each lure rests halfway along its path ----------
  if (reduce) document.querySelectorAll(".runner").forEach(function (g) {
    var track = g.parentNode.querySelector(".track"), m = g.querySelector("animateMotion");
    if (m) g.removeChild(m);
    var p = track.getPointAtLength(track.getTotalLength() / 2);
    g.setAttribute("transform", "translate(" + p.x + " " + p.y + ")");
  });

  // ---------- Lure box tabs ----------
  var btns = document.querySelectorAll(".lure-btn");
  function choose(b, focus) {
    btns.forEach(function (o) { o.setAttribute("aria-selected", o === b ? "true" : "false"); o.tabIndex = o === b ? 0 : -1; });
    document.querySelectorAll(".lure-panel").forEach(function (p) { p.hidden = p.id !== "lp-" + b.dataset.lure; });
    var svg = document.querySelector("#lp-" + b.dataset.lure + " svg");
    if (svg && svg.setCurrentTime) svg.setCurrentTime(0);
    if (focus) b.focus();
  }
  btns.forEach(function (b, i) {
    if (i) b.tabIndex = -1;
    b.addEventListener("click", function () { choose(b); });
    b.addEventListener("keydown", function (e) {
      var by = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (by) { e.preventDefault(); choose(btns[(i + by + btns.length) % btns.length], true); }
    });
  });

  // ---------- One fish, start to finish ----------
  document.querySelectorAll(".moves button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll(".moves button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
      document.querySelectorAll(".phone img").forEach(function (i) { i.hidden = i.dataset.shot !== b.dataset.shot; });
    });
  });

  // ---------- Same rocks, five skies: neighbours fade into each other ----------
  var dial = document.querySelector(".dial input");
  if (dial) {
    var skies = document.querySelectorAll(".skies img"), marks = document.querySelectorAll(".marks button"), names = dial.dataset.names.split("|"), going = 0;
    var show = function () {
      var v = +dial.value, near = Math.round(v);
      skies.forEach(function (im, i) { im.style.opacity = i <= v ? 1 : Math.max(0, 1 - (i - v)); });
      marks.forEach(function (m, i) { m.setAttribute("aria-pressed", i === near ? "true" : "false"); });
      dial.setAttribute("aria-valuetext", names[near]);
      dial.closest(".day").dataset.sky = near;
    };
    var glide = function (to) {
      cancelAnimationFrame(going);
      if (reduce) { dial.value = to; show(); return; }
      var from = +dial.value, t0 = performance.now(), len = 350 + 250 * Math.abs(to - from);
      (function run(t) {
        var x = Math.min(1, Math.max(0, (t - t0) / len)); x = x * x * (3 - 2 * x);
        dial.value = from + (to - from) * x; show();
        if (x < 1) going = requestAnimationFrame(run);
      })(t0);
    };
    dial.addEventListener("input", function () { cancelAnimationFrame(going); show(); });
    dial.addEventListener("keydown", function (e) {
      var by = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
      if (by) { e.preventDefault(); glide(Math.max(0, Math.min(4, Math.round(+dial.value) + by))); }
    });
    marks.forEach(function (m) { m.addEventListener("click", function () { glide(+m.dataset.at); }); });
    show();
  }

  // ---------- The fish by size ----------
  var strip = document.querySelector(".strip-box");
  if (strip) {
    var turns = document.querySelectorAll("[data-turn]");
    var ends = function () {
      turns[0].disabled = strip.scrollLeft < 8;
      turns[1].disabled = strip.scrollLeft > strip.scrollWidth - strip.clientWidth - 8;
    };
    turns.forEach(function (b) {
      b.addEventListener("click", function () { strip.scrollBy({ left: b.dataset.turn * strip.clientWidth * 0.8, behavior: reduce ? "auto" : "smooth" }); });
    });
    strip.addEventListener("scroll", ends, { passive: true });
    ends();
  }

  // ---------- Fifty waters ----------
  var pic = document.querySelector(".water-pic");
  if (pic) {
    var card = document.querySelector(".water-card"), chosen;
    document.querySelectorAll(".names button").forEach(function (b) {
      var src = "/assets/art/water/" + b.dataset.water + ".webp";
      b.addEventListener("pointerenter", function () { new Image().src = src; });
      b.addEventListener("click", function () {
        chosen = b;
        document.querySelectorAll(".names button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
        card.querySelector("h3").textContent = b.dataset.name;
        card.querySelector(".w-note").textContent = b.dataset.note;
        card.querySelector(".w-fish span").textContent = b.dataset.fish;
        card.querySelector("a").href = b.dataset.href;
        var im = new Image();
        im.onload = function () {
          if (chosen !== b) return;
          if (!reduce && pic.animate && innerWidth > 760) {
            var old = pic.cloneNode(); old.className = "water-pic leaving"; old.alt = ""; old.removeAttribute("loading");
            pic.after(old);
            old.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 420, easing: "ease" }).onfinish = function () { old.remove(); };
          }
          pic.src = src; pic.alt = b.dataset.name;
        };
        im.src = src;
      });
    });
  }

  // ---------- Live bite forecast ----------
  var root = document.getElementById("fc");
  if (!root || !window.LunkerForecast) return;
  var zh = root.dataset.lang === "zh";
  var F = window.LunkerForecast;

  var N = zh ? {
    lures: { spinner: "亮片", minnow: "米诺", softPlasticTexas: "软虫", popper: "波爬", frog: "雷蛙", crankbait: "摇滚饵", glowSpoon: "夜光匙", footballJig: "铅头钩", dropShot: "倒吊" },
    mood: { hot: "爆口", normal: "普通", slow: "沉寂" },
    moodLine: { hot: "鱼正在疯咬，赶紧抛！", normal: "有口，但要找对饵和位置。", slow: "鱼不太开口，换慢饵或等下一波。" },
    hotNow: "爆口中，还剩", nextHot: "下一波爆口", noHot: "一小时内没有爆口", in: "后",
    now: "现在", m30: "30 分钟", m60: "60 分钟", strip: "未来一小时的鱼口",
    sky: { clear: "晴", partlyCloudy: "多云", overcast: "阴", rain: "雨" },
    wind: function (w) { return "风\u00a0" + w.toFixed(1) + "\u00a0米/秒"; },
    pressure: { falling: "气压下降", steady: "气压平稳", rising: "气压上升" },
    pressureNote: { falling: "锋面前，鱼口好", steady: "正常", rising: "锋面过后，鱼偏懒" },
    water: "水温", weather: "天气", press: "气压", season: "当季", none: "暂无突出鱼种",
    seasonName: { winter: "冬季", preSpawn: "产卵前", spawn: "产卵期", summer: "夏季", fall: "秋季" },
    use: "用", tide: "潮水",
    tideStage: { flooding: "涨潮", ebbing: "落潮", high: "满潮", low: "干潮" },
    toHigh: "后满潮", toLow: "后干潮", tideNote: "流水时鱼口最好",
    best: "此刻最好的钓点", bestNow: "此刻最好", regions: "地区",
  } : {
    lures: { spinner: "spinner", minnow: "minnow", softPlasticTexas: "soft plastic", popper: "popper", frog: "frog", crankbait: "crankbait", glowSpoon: "glow spoon", footballJig: "football jig", dropShot: "drop shot" },
    mood: { hot: "Hot bite", normal: "Steady", slow: "Slow" },
    moodLine: { hot: "Fish are chewing. Get a lure in the water.", normal: "They’ll bite if you find the right lure and spot.", slow: "Tough bite. Slow down, or wait for the next spell." },
    hotNow: "Hot bite on, ends in", nextHot: "Next hot bite in", noHot: "No hot bite in the next hour", in: "",
    now: "now", m30: "+30 min", m60: "+60 min", strip: "The next hour",
    sky: { clear: "Clear", partlyCloudy: "Partly cloudy", overcast: "Overcast", rain: "Rain" },
    wind: function (w) { return "wind " + (w * 2.237).toFixed(0) + " mph"; },
    pressure: { falling: "Pressure falling", steady: "Pressure steady", rising: "Pressure rising" },
    pressureNote: { falling: "Front coming: fish feed", steady: "Normal", rising: "After the front: fish sulk" },
    water: "Water", weather: "Sky", press: "Barometer", season: "In season", none: "Nothing stands out",
    seasonName: { winter: "Winter", preSpawn: "Pre-spawn", spawn: "Spawn", summer: "Summer", fall: "Fall" },
    use: "on a", tide: "Tide",
    tideStage: { flooding: "Flooding", ebbing: "Ebbing", high: "High slack", low: "Low slack" },
    toHigh: "to high water", toLow: "to low water", tideNote: "Moving water fishes best",
    best: "Best water right now", bestNow: "Best now", regions: "Region",
  };

  var ICON = {
    clear: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="5" fill="#ffc75a"/><g stroke="#ffc75a" stroke-width="2" stroke-linecap="round"><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1"/></g></svg>',
    partlyCloudy: '<svg viewBox="0 0 24 24"><circle cx="9" cy="9" r="4" fill="#ffc75a"/><path d="M7 19h11a4 4 0 0 0 0-8 5 5 0 0 0-9.6 1.6A3.3 3.3 0 0 0 7 19z" fill="#cfd8dc"/></svg>',
    overcast: '<svg viewBox="0 0 24 24"><path d="M6 19h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.4 1.8A3.7 3.7 0 0 0 6 19z" fill="#9aa8ad"/></svg>',
    rain: '<svg viewBox="0 0 24 24"><path d="M6 15h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.4 1.8A3.7 3.7 0 0 0 6 15z" fill="#9aa8ad"/><g stroke="#6fb3e0" stroke-width="2" stroke-linecap="round"><path d="M8 18l-1 3M12 18l-1 3M16 18l-1 3"/></g></svg>',
  };
  var ARROW = { falling: "↓", steady: "→", rising: "↑" };

  function mmss(s) { s = Math.max(0, Math.round(s)); var m = Math.floor(s / 60), r = s % 60; return (m < 10 ? "0" : "") + m + ":" + (r < 10 ? "0" : "") + r; }
  function hm(min) { var h = Math.floor(min / 60), m = min % 60; return zh ? (h ? h + " 小时 " : "") + m + " 分" : (h ? h + " h " : "") + m + " min"; }
  function temp(c) { return zh ? Math.round(c) + "°C" : Math.round(c * 9 / 5 + 32) + "°F (" + Math.round(c) + "°C)"; }

  var spotsEl = root.querySelector(".fc-spots"), mainEl = root.querySelector(".fc-main");
  var G = window.LunkerGame, L = zh ? 1 : 0;
  function spotName(id) { return G.spots[id].name[L]; }
  var data = F.forecast(new Date());
  var current = root.dataset.spot || data.slice().sort(function (a, b) { return b.activity - a.activity; })[0].spot;

  // Fifty waters are too many for one row: the best six right now, or one part of the world.
  var region = root.dataset.spot ? G.spots[current].region : "";
  var bar = document.createElement("div");
  bar.className = "fc-regions"; bar.setAttribute("role", "group"); bar.setAttribute("aria-label", N.regions);
  [{ id: "", name: [N.bestNow, N.bestNow] }].concat(G.regions).forEach(function (r) {
    var b = document.createElement("button");
    b.type = "button"; b.textContent = r.name[L]; b.dataset.region = r.id;
    b.addEventListener("click", function () {
      region = r.id;
      current = shown()[0].spot;
      render();
      revealChosen();
    });
    bar.appendChild(b);
  });
  root.insertBefore(bar, spotsEl);
  // On a phone both rows scroll sideways: bring what is chosen into view (sideways only, never the page).
  function reveal(row, el) {
    if (el) row.scrollLeft += el.getBoundingClientRect().left - row.getBoundingClientRect().left - parseFloat(getComputedStyle(row).paddingLeft);
  }
  function revealChosen() {
    reveal(bar, bar.querySelector('[aria-pressed="true"]'));
    reveal(spotsEl, spotsEl.querySelector('[aria-selected="true"]'));
  }
  function byActivity(a, b) { return b.activity - a.activity; }
  function shown() {
    if (region) return data.filter(function (d) { return G.spots[d.spot].region === region; });
    var top = data.slice().sort(byActivity).slice(0, 6);
    // The one being read stays in the row when others overtake it.
    if (!top.some(function (d) { return d.spot === current; })) top[5] = data.filter(function (d) { return d.spot === current; })[0];
    return top;
  }

  function chips() {
    var left = spotsEl.scrollLeft;
    spotsEl.innerHTML = "";
    bar.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.region === region ? "true" : "false"); });
    shown().forEach(function (d) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "fc-chip mood-" + d.mood; b.setAttribute("role", "tab");
      b.setAttribute("aria-selected", d.spot === current ? "true" : "false");
      b.innerHTML =
        '<img src="/assets/art/water/' + d.spot + '.webp" width="104" height="64" alt="" loading="lazy">' +
        '<span class="fc-chip-text"><span class="n"></span><span class="m"><i></i><b></b></span></span>' +
        '<span class="act">×' + d.activity.toFixed(2) + '</span>';
      b.querySelector(".n").textContent = spotName(d.spot);
      b.querySelector(".m b").textContent = N.mood[d.mood];
      b.addEventListener("click", function () { current = d.spot; render(); });
      spotsEl.appendChild(b);
    });
    spotsEl.scrollLeft = left;
  }

  function render() {
    var now = Date.now() / 1000;
    data = F.forecast(new Date());
    chips();
    var d = data.filter(function (x) { return x.spot === current; })[0];
    var hotNow = d.spells[0].level >= 1.3;
    var cdHtml = hotNow
      ? '<span class="cd-label">' + N.hotNow + '</span><span class="cd-val"><b data-cd="' + d.spells[0].end + '">' + mmss(d.spells[0].end - now) + '</b></span>'
      : d.nextHot
        ? '<span class="cd-label">' + N.nextHot + '</span><span class="cd-val"><b data-cd="' + d.nextHot.start + '">' + mmss(d.nextHot.start - now) + '</b>' + (N.in ? '<small>' + N.in + '</small>' : "") + '</span>'
        : '<span class="cd-label cd-none">' + N.noHot + '</span>';

    var bars = d.spells.map(function (s, i) {
      var h = Math.round(18 + (s.level - 0.3) / 1.5 * 82);
      var cls = s.level >= 1.3 ? "hot" : s.level < 0.6 ? "slow" : "normal";
      var frac = i === 0 ? Math.min(1, Math.max(0, (now - s.start) / 360)) : 0;
      return '<li class="' + cls + (i === 0 ? " now" : "") + '" style="--h:' + h + '%">' + (i === 0 ? '<i style="--p:' + (frac * 100).toFixed(0) + '%"></i>' : "") + "</li>";
    }).join("");

    var w = d.weather, hot = d.inSeason;
    var tiles = [
      '<div class="tile"><span class="k">' + N.weather + '</span><span class="ico">' + ICON[w.sky] + '</span><b>' + N.sky[w.sky] + '</b><small>' + N.wind(w.wind) + '</small></div>',
      '<div class="tile p-' + w.pressure + '"><span class="k">' + N.press + '</span><span class="big">' + ARROW[w.pressure] + '</span><b>' + N.pressure[w.pressure] + '</b><small>' + N.pressureNote[w.pressure] + '</small></div>',
      '<div class="tile"><span class="k">' + N.water + '</span><span class="big">' + temp(d.water).split(" ")[0] + '</span><b>' + N.seasonName[d.season] + '</b><small>' + (zh ? "" : temp(d.water).split(" ")[1] || "") + '</small></div>',
      '<div class="tile"><span class="k">' + N.season + '</span>' + (hot ? '<img class="tfish" src="/assets/art/fish/' + hot.species + '.webp" alt=""><b>' + G.species[hot.species].name[L] + '</b><small>' + N.use + (zh ? "" : " ") + N.lures[hot.lure] + '</small>' : '<b>' + N.none + '</b>') + '</div>',
    ];
    if (d.tide) {
      var td = d.tide, speed = Math.min(0.55, Math.max(0.05, 0.05 + 0.5 * Math.abs(td.flow) * td.spring));
      var flowTxt = zh ? "流速 " + speed.toFixed(2) + " 米/秒" : "current " + (speed * 1.944).toFixed(1) + " kn";
      tiles.push(
        '<div class="tile tide"><div class="tide-head"><span class="k">' + N.tide + '</span>' + tideSvg(td) + '</div>' +
        '<div class="tide-meta"><b>' + N.tideStage[td.stage] + ' · ' + flowTxt + '</b><small>' + hm(td.minutesToTurn) + (zh ? "" : " ") + (td.nextTurnIsHigh ? N.toHigh : N.toLow) + ' · ' + N.tideNote + '</small></div></div>'
      );
    }

    var best = data.slice().sort(function (a, b) { return b.activity - a.activity; })[0];
    mainEl.innerHTML =
      '<div class="fc-card mood-' + d.mood + '">' +
      '<div class="fc-top">' +
        '<div class="moodring"><span>' + N.mood[d.mood] + '</span><small>×' + d.activity.toFixed(2) + '</small></div>' +
        '<div class="fc-lines"><h3></h3><p class="ml">' + N.moodLine[d.mood] + '</p></div>' +
        '<div class="cd">' + cdHtml + '</div>' +
      '</div>' +
      '<div class="strip"><div class="strip-head"><span class="k">' + N.strip + '</span></div><ol>' + bars + '</ol><div class="ticks"><span>' + N.now + '</span><span>' + N.m30 + '</span><span>' + N.m60 + '</span></div></div>' +
      '<div class="tiles' + (d.tide ? " has-tide" : "") + '">' + tiles.join("") + '</div>' +
      '<div class="fc-foot"><p class="best"><i class="live-dot" aria-hidden="true"></i><span>' + N.best + ': <b></b> · ' + N.mood[best.mood] + '</span></p></div></div>';
    mainEl.querySelector("h3").textContent = spotName(d.spot);
    mainEl.querySelector(".best b").textContent = spotName(best.spot);
  }

  function tideSvg(td) {
    // 12.4 h of tide centred on now; the dot is now.
    var pts = [], phase = Math.atan2(-td.flow, td.height);
    for (var i = 0; i <= 48; i++) {
      var a = phase + (i - 24) / 48 * 2 * Math.PI;
      pts.push((i * 2.5).toFixed(1) + "," + (20 - Math.cos(a) * 14).toFixed(1));
    }
    return '<svg class="tidesvg" viewBox="0 0 120 40" aria-hidden="true"><polyline points="' + pts.join(" ") + '" fill="none" stroke="#7fc8c0" stroke-width="2"/><circle cx="60" cy="' + (20 - td.height * 14).toFixed(1) + '" r="4" fill="#ff9d4d"/></svg>';
  }

  render();
  revealChosen();
  // Countdown every second; full recompute every 15 s (spells blend over 90 s, weather over minutes).
  setInterval(function () {
    var now = Date.now() / 1000, stale = false;
    root.querySelectorAll("[data-cd]").forEach(function (el) {
      var left = +el.dataset.cd - now;
      if (left <= 0) stale = true; else el.textContent = mmss(left);
    });
    if (stale) render();
  }, 1000);
  setInterval(render, 15000);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) render(); });
})();
