// Compares the site's forecast with the game's own numbers (build/forecast_checks.json, written by the game).
// TZ=UTC node build/check_forecast.mjs
import { readFileSync } from "node:fs";
const at = (p) => new URL(p, import.meta.url);
for (const f of ["game-data.js", "forecast.js"]) (0, eval)(readFileSync(at(`../public/assets/${f}`), "utf8"));
const F = globalThis.LunkerForecast, checks = JSON.parse(readFileSync(at("forecast_checks.json"), "utf8"));
const bad = [], seen = new Map();
for (const c of checks) {
  const date = new Date(c.time * 1000);
  if (!seen.has(c.time)) seen.set(c.time, F.forecast(date));
  const d = seen.get(c.time).find((x) => x.spot === c.spot);
  const near = (name, a, b) => { if (Math.abs(a - b) > 1e-6) bad.push(`${c.spot} @${c.time} ${name}: site ${a}, game ${b}`); };
  near("activity", d.activity, c.activity); near("cloud", d.weather.cloud, c.cloud); near("rain", d.weather.rain, c.rain);
  near("wind", d.weather.wind, c.wind); near("water", d.water, c.water);
  const same = (name, a, b) => { if (a !== b) bad.push(`${c.spot} @${c.time} ${name}: site ${a}, game ${b}`); };
  same("pressure", d.weather.pressure, c.pressure); same("season", d.season, c.season); same("in season", d.inSeason?.species ?? "", c.inSeason);
}
console.log(bad.length ? bad.slice(0, 20).join("\n") + `\n${bad.length} differences` : `forecast matches the game: ${checks.length} checks`);
process.exit(bad.length ? 1 : 0);
