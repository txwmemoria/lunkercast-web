#!/usr/bin/env python3
"""Brings the game's waters and fish into the site.

    TEST_RUNNER_WEB_EXPORT=<folder> xcodebuild test … -only-testing:LunkercastTests/WebExportTool   (in the game's repo)
    python3 build/import_game.py <folder> <path of the game's repo>

Writes build/game.json (facts and texts), public/assets/fish/*.jpg, public/assets/media/spot-*.jpg. Needs ffmpeg.
"""
import glob
import json
import os
import subprocess
import sys

export, repo = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(here, "..", "public", "assets")
game = json.load(open(os.path.join(export, "game.json")))
strings = json.load(open(os.path.join(repo, "Lunkercast/Resources/Localizable.xcstrings")))["strings"]


def text(key, lang):
    return strings[key]["localizations"][lang]["stringUnit"]["value"]


def both(key):
    return [text(key, "en"), text(key, "zh-Hans")]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


regions = []
for s in game["spots"]:
    s["name"], s["short"], s["desc"] = both(s.pop("nameKey")), both(s.pop("shortKey")), both(s.pop("descKey"))
    if s["region"] not in regions:
        regions.append(s["region"])
    still = glob.glob(os.path.join(repo, "Lunkercast/Resources/Assets.xcassets", s.pop("still") + ".imageset", "still.*"))[0]
    # The waterline and what stands behind it are in the upper part of the picture.
    ffmpeg("-i", still, "-vf", "crop=iw:iw*760/611:0:0,scale=611:760:flags=lanczos", "-q:v", "4", os.path.join(assets, f"media/spot-{s['id']}.jpg"))
for f in game["species"]:
    f["name"], f["desc"] = both(f.pop("nameKey")), both(f.pop("descKey"))
    ffmpeg("-f", "lavfi", "-i", "color=0x10241b:s=520x303", "-i", os.path.join(export, "fish", f["id"] + ".png"),
           "-filter_complex", "[1]scale=520:303:flags=lanczos[f];[0][f]overlay", "-frames:v", "1", "-q:v", "3", os.path.join(assets, f"fish/{f['id']}.jpg"))
order = ["china", "northernAmerica", "southernAmerica", "americanCoasts", "japan", "nordic", "centralEurope", "southAsia", "tropicalRivers", "oceania"]
game["regions"] = [{"id": r, "name": both("region." + r)} for r in sorted(regions, key=order.index)]
checks = game.pop("checks")
json.dump(game, open(os.path.join(here, "game.json"), "w"), ensure_ascii=False, indent=1)
json.dump(checks, open(os.path.join(here, "forecast_checks.json"), "w"))
print(len(game["spots"]), "waters,", len(game["species"]), "fish,", len(checks), "forecast checks")
