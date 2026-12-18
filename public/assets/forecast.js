// Lunkercast bite forecast — a line-for-line port of the game's real-clock models, so the site and the game agree.
// Sources in the game: FeedingWindow.swift, WeatherModel.swift, TideModel.swift, SeasonModel.swift, SeededRNG.swift.
// Everything is computed in the browser from the current time; nothing is fetched.
(function (global) {
  "use strict";
  const M64 = (1n << 64n) - 1n;
  const u64 = (x) => BigInt.asUintN(64, x);

  // SeededRNG (SplitMix64)
  function rng(seed) {
    let state = u64(seed);
    return {
      next() {
        state = u64(state + 0x9E3779B97F4A7C15n);
        let z = state;
        z = u64((z ^ (z >> 30n)) * 0xBF58476D1CE4E5B9n);
        z = u64((z ^ (z >> 27n)) * 0x94D049BB133111EBn);
        return z ^ (z >> 31n);
      },
      unit() { return Number(this.next() >> 11n) / 9007199254740992; },
      range(lo, hi) { return lo + this.unit() * (hi - lo); },
    };
  }
  const bits = (i) => u64(BigInt(i)); // UInt64(bitPattern: Int64)

  function fnv(s) {
    let h = 0xCBF29CE484222325n;
    for (const b of new TextEncoder().encode(s)) h = u64((h ^ BigInt(b)) * 0x100000001B3n);
    return h;
  }

  // ---------- Feeding window (a new spell every 6 min, blended over 90 s) ----------
  const SPELL = 360, BLEND = 90;
  function spellLevel(spell, spot) {
    const g = rng(u64(bits(spell) * 0x9E3779B97F4A7C15n) ^ fnv(spot));
    const u = g.unit(), v = g.unit();
    if (u < 0.25) return 0.30 + 0.25 * v;
    if (u < 0.75) return 0.75 + 0.40 * v;
    return 1.30 + 0.50 * v;
  }
  function activity(t, spot) {
    const shifted = t + Number(fnv(spot) % 360n);
    const idx = Math.floor(shifted / SPELL);
    const x = Math.min(1, (shifted - idx * SPELL) / BLEND);
    const s = x * x * (3 - 2 * x);
    const prev = spellLevel(idx - 1, spot), cur = spellLevel(idx, spot);
    return prev + (cur - prev) * s;
  }
  // Upcoming spells: [{start, end, level}] in epoch seconds.
  function spells(t, spot, count) {
    const off = Number(fnv(spot) % 360n);
    const idx = Math.floor((t + off) / SPELL);
    const out = [];
    for (let i = 0; i < count; i++) {
      const start = (idx + i) * SPELL - off;
      out.push({ start, end: start + SPELL, level: spellLevel(idx + i, spot) });
    }
    return out;
  }
  const mood = (a) => (a < 0.6 ? "slow" : a < 1.2 ? "normal" : "hot");

  // ---------- Weather (20-min spells on a front chain) ----------
  const W_EPOCH = 1767225600, W_SPELL = 1200, W_BASE_BLEND = 180;
  const T_SALT = 0x5745415448455201n, A_SALT = 0x5745415448455202n;
  const SHIFT = { reservoirBay: 0, mountainStream: 180, weedPond: -120, riverBend: 300, nightDock: -240, rockyJetty: 420 };
  const WIND = { reservoirBay: 0.6, nightDock: 0.3, rockyJetty: 0.9, weedPond: -0.2, riverBend: -0.1, mountainStream: -0.4 };
  const STREAM = { mountainStream: true, riverBend: true };
  function wrng(spell, salt) {
    let s = u64(bits(spell) * 0x9E3779B97F4A7C15n) ^ salt;
    s = u64((s ^ (s >> 30n)) * 0xBF58476D1CE4E5B9n);
    s = u64((s ^ (s >> 27n)) * 0x94D049BB133111EBn);
    s ^= s >> 31n;
    return rng(s);
  }
  const roll = (i) => wrng(i, T_SALT).unit();
  const SKY = { clear: "clear", partlyCloudy: "partlyCloudy", overcast: "overcast", rain1: "rain", rain2: "rain", rain3: "rain" };
  function step(st, u) {
    switch (st) {
      case "clear": return u < 0.52 ? "clear" : "partlyCloudy";
      case "partlyCloudy": return u < 0.18 ? "clear" : u < 0.54 ? "partlyCloudy" : "overcast";
      case "overcast": return u < 0.08 ? "clear" : u < 0.24 ? "partlyCloudy" : u < 0.52 ? "overcast" : "rain1";
      case "rain1": return u < 0.65 ? "clear" : "rain2";
      case "rain2": return u < 0.75 ? "clear" : "rain3";
      default: return "clear";
    }
  }
  function skyWindow(index) {
    const startTarget = index - 2;
    let anchor = startTarget, steps = 0;
    while (steps < 1024) { if (roll(anchor) < 0.08) break; anchor--; steps++; }
    let st = "clear";
    const w = { prev2: "clear", prev1: "clear", curr: "clear", next1: "clear" };
    if (anchor === startTarget) w.prev2 = SKY[st];
    for (let i = anchor + 1; i <= index + 1; i++) {
      st = step(st, roll(i));
      if (i === index - 2) w.prev2 = SKY[st];
      else if (i === index - 1) w.prev1 = SKY[st];
      else if (i === index) w.curr = SKY[st];
      else if (i === index + 1) w.next1 = SKY[st];
    }
    return w;
  }
  function spellValues(index, sky, spot) {
    const g = wrng(index, A_SALT);
    let cloud, rain, wind;
    if (sky === "clear") { cloud = g.range(0, 0.30); rain = 0; wind = g.range(0.5, 4.0); }
    else if (sky === "partlyCloudy") { cloud = g.range(0.38, 0.72); rain = 0; wind = g.range(1.0, 5.0); }
    else if (sky === "overcast") { cloud = g.range(0.78, 0.96); rain = 0; wind = g.range(2.0, 6.5); }
    else { cloud = g.range(0.85, 1.0); rain = g.range(0.25, 0.90); wind = g.range(2.5, 7.0); }
    g.range(-Math.PI, Math.PI); // wind direction (unused here, keeps the sequence)
    const spotWind = Math.max(0, Math.min(8, (wind + WIND[spot]) * (STREAM[spot] ? 0.8 : 1.0)));
    return { cloud, rain, wind: spotWind };
  }
  const smooth = (x) => { const u = Math.min(1, Math.max(0, x)); return u * u * (3 - 2 * u); };
  function weather(t, spot) {
    const shifted = t - W_EPOCH - SHIFT[spot];
    const idx = Math.floor(shifted / W_SPELL);
    const elapsed = shifted - idx * W_SPELL;
    const w = skyWindow(idx);
    const p = spellValues(idx - 1, w.prev1, spot), c = spellValues(idx, w.curr, spot);
    const blend = Math.max(W_BASE_BLEND, Math.abs(c.cloud - p.cloud) * 15 / 0.048,
      Math.abs(c.rain - p.rain) * 15 / 0.048, Math.abs(c.wind - p.wind) * 15 / 0.38);
    const k = smooth(elapsed / blend);
    const cloud = p.cloud + (c.cloud - p.cloud) * k, rain = p.rain + (c.rain - p.rain) * k, wind = p.wind + (c.wind - p.wind) * k;
    const frac = elapsed / W_SPELL;
    let pressure = "steady";
    if (w.next1 === "rain" || (w.curr === "rain" && frac < 0.5)) pressure = "falling";
    else if (w.curr !== "rain" && (w.prev1 === "rain" || w.prev2 === "rain")) pressure = "rising";
    const sky = rain > 0.15 ? "rain" : cloud >= 0.75 ? "overcast" : cloud >= 0.35 ? "partlyCloudy" : "clear";
    return { sky, cloud, rain, wind, pressure, nextChange: W_EPOCH + SHIFT[spot] + (idx + 1) * W_SPELL };
  }

  // ---------- Tide (M2 cycle, jetty only) ----------
  const M2 = 745.2 * 60, HW = 1767435300, SYN = 29.530588853 * 86400, NEW_MOON = 1768765920;
  const frac = (v) => { let f = v % 1; if (f < 0) f += 1; if (f >= 1) f = 0; return f; };
  function tide(t) {
    const elapsed = t - HW;
    const ang = 2 * Math.PI * frac(elapsed / M2);
    const height = Math.cos(ang), flow = -Math.sin(ang);
    const stage = Math.abs(flow) < 0.25 ? (height > 0 ? "high" : "low") : flow > 0 ? "flooding" : "ebbing";
    const half = M2 / 2, next = Math.floor(elapsed / half) + 1;
    const toTurn = Math.max(0, Math.floor((next * half - elapsed) / 60));
    const phase = frac((t - NEW_MOON) / SYN);
    const spring = 0.8 + 0.2 * Math.cos(4 * Math.PI * phase);
    return { height, flow, stage, spring, minutesToTurn: toTurn, nextTurnIsHigh: next % 2 === 0, moon: phase };
  }
  function tideBite(td) {
    let m = 0.8 + 0.45 * Math.abs(td.flow) * td.spring;
    if (td.stage === "flooding") m += 0.05;
    return Math.min(1.3, Math.max(0.75, m));
  }

  // ---------- Season (water temperature and the fish it favours) ----------
  const WATER = { reservoirBay: [15, 10], weedPond: [17, 11], nightDock: [14, 9], riverBend: [13, 9], mountainStream: [10, 6], rockyJetty: [17, 7] };
  const COMFORT = {
    largemouthBass: [18, 28], smallmouthBass: [15, 24], bluegill: [20, 29], snakehead: [20, 30], topmouthCulter: [16, 27],
    channelCatfish: [20, 29], chineseHookSnout: [14, 24], bandedStreamBarb: [12, 22], rainbowTrout: [8, 17], walleye: [10, 20],
    northernPike: [8, 19], redDrum: [18, 30], stripedBass: [11, 22],
  };
  const COLD = { rainbowTrout: 1, walleye: 1, northernPike: 1 };
  const BASS = { largemouthBass: 1, smallmouthBass: 1 };
  const ORDER = ["largemouthBass", "topmouthCulter", "chineseHookSnout", "bandedStreamBarb", "snakehead", "smallmouthBass",
    "rainbowTrout", "bluegill", "walleye", "channelCatfish", "northernPike", "redDrum", "stripedBass"];
  const NATIVE = {
    largemouthBass: ["reservoirBay", "weedPond"], topmouthCulter: ["reservoirBay"], chineseHookSnout: ["mountainStream"],
    bandedStreamBarb: ["mountainStream"], snakehead: ["weedPond"], smallmouthBass: ["riverBend"], rainbowTrout: ["riverBend"],
    bluegill: ["reservoirBay"], walleye: ["nightDock"], channelCatfish: ["nightDock"], northernPike: ["reservoirBay"],
    redDrum: ["rockyJetty"], stripedBass: ["rockyJetty"],
  };
  const LURES = ["spinner", "minnow", "softPlasticTexas", "popper", "frog", "crankbait", "glowSpoon", "footballJig", "dropShot"];
  const SOUTH = ["AU", "NZ", "AR", "CL", "UY", "ZA", "BR", "PY", "BO", "PE"];

  function seasonAt(date, spot) {
    let d = new Date(date.getTime());
    let region = "";
    try { region = (new Intl.Locale(navigator.language).maximize().region || "").toUpperCase(); } catch (e) {}
    if (SOUTH.includes(region)) d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 182, d.getHours());
    const start = new Date(d.getFullYear(), 0, 1);
    const day = Math.floor((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - start) / 86400000) + 1;
    const daysInYear = ((y) => (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0 ? 366 : 365)(d.getFullYear());
    const m = d.getMonth() + 1;
    const season = [12, 1, 2].includes(m) ? "winter" : m <= 4 ? "preSpawn" : m <= 6 ? "spawn" : m <= 8 ? "summer" : "fall";
    const [mean, amp] = WATER[spot];
    const water = Math.min(31, Math.max(2, mean + amp * Math.cos(2 * Math.PI * (day - 210) / daysInYear)));
    return { season, water };
  }
  function seasonBite(species, lure, s) {
    const [lo, hi] = COMFORT[species], temp = s.water;
    let tf = temp < lo ? Math.max(0.78, 1 - 0.03 * (lo - temp)) : temp > hi ? Math.max(0.78, 1 - 0.03 * (temp - hi)) : 1;
    let f = s.season === "preSpawn" && BASS[species] ? Math.max(1, tf) : tf;
    if (COLD[species] && (s.season === "winter" || (s.season === "fall" && temp < 10))) f *= 1.12;
    if (s.season === "summer" && lo >= 20) f *= 1.08;
    const moving = lure === "spinner" || lure === "crankbait" || lure === "minnow";
    if (BASS[species]) {
      if (s.season === "preSpawn") f *= 1.12;
      else if (s.season === "spawn") { if (moving) f *= 0.94; else if (["softPlasticTexas", "footballJig", "dropShot"].includes(lure)) f *= 1.08; }
    }
    if (s.season === "fall" && moving) f *= 1.08;
    if (lure === "popper" || lure === "frog") {
      if (temp < 14) f *= 1 - 0.25 * Math.min(1, Math.max(0, (14 - temp) / 6));
      if (s.season === "summer") f *= 1.08;
    }
    if (temp < 10 && (lure === "softPlasticTexas" || lure === "glowSpoon")) f *= 1.08;
    else if (lure === "footballJig" && temp < 14) f *= temp < 10 ? 1.14 : 1.06;
    else if (lure === "dropShot") { if (temp < 14) f *= temp < 10 ? 1.15 : 1.07; else if (s.season === "summer" && temp > 22) f *= 0.94; }
    return Math.min(1.3, Math.max(0.7, f));
  }
  function inSeason(spot, s) {
    let best = null;
    for (const sp of ORDER) {
      if (!NATIVE[sp].includes(spot)) continue;
      let top = -1, lure = null;
      for (const l of LURES) { const v = seasonBite(sp, l, s); if (v > top) { top = v; lure = l; } }
      if (!best || top > best.value) best = { species: sp, value: top, lure };
    }
    return best && best.value >= 1.10 ? best : null;
  }

  const SPOTS = ["reservoirBay", "mountainStream", "weedPond", "riverBend", "nightDock", "rockyJetty"];
  function forecast(date) {
    const t = date.getTime() / 1000;
    return SPOTS.map((spot) => {
      const s = seasonAt(date, spot);
      const a = activity(t, spot);
      const list = spells(t, spot, 11);
      const nextHot = list.slice(1).find((x) => x.level >= 1.3) || null;
      const out = { spot, activity: a, mood: mood(a), spells: list, nextHot, weather: weather(t, spot), season: s.season, water: s.water, inSeason: inSeason(spot, s) };
      if (spot === "rockyJetty") { out.tide = tide(t); out.tideBite = tideBite(out.tide); }
      return out;
    });
  }

  global.LunkerForecast = { forecast, activity, weather, tide, seasonAt, inSeason, spellLevel, SPOTS };
})(typeof window !== "undefined" ? window : globalThis);
