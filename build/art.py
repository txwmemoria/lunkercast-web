"""Facts about the cut-out pictures (public/assets/art), taken from the game by its test `WebArtTool`."""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
ART = json.load(open(os.path.join(_HERE, "art.json")))
FISH = ART["fish"]  # id -> {"cm": longest in the game, "w": px, "h": px}
MEDALS = ART["medals"]


def pack(height=104, gap=6, label=10):
    """Places every fish in a strip `height` cm tall, longest first; smaller ones fill the holes between the big ones.
    Returns [(id, x, y, w, h)] in cm (y from the top) and the strip's length. The first place is a phone's, to scale."""
    boxes = [(0, 0, 22, 34)]
    out = []

    def free(x, y, w, h):
        return y + h <= height and all(x >= a + c + gap or a >= x + w + gap or y >= b + d or b >= y + h for a, b, c, d in boxes)

    for fid in sorted(FISH, key=lambda f: -FISH[f]["cm"]):
        w = FISH[fid]["cm"]
        h = w * FISH[fid]["h"] / FISH[fid]["w"] + label
        xs = sorted({0, *(a + c + gap for a, _, c, _ in boxes)})
        ys = sorted({0, height - h, *(b + d for _, b, _, d in boxes), *(b - h for _, b, _, _ in boxes if b >= h)})
        x, y = next((x, y) for x in xs for y in ys if y >= 0 and free(x, y, max(w, 44), h))
        boxes.append((x, y, max(w, 44), h))
        out.append((fid, x, round(y, 1), w, h - label))
    return out, max(a + c for a, _, c, _ in boxes)
