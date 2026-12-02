"""Place official tac-map markers onto the Reddit callout maps.

Fits x_r = a*x + b and y_r = c*y + d per map (least squares) from anchor pairs:
Domination flags (white A/B/C squares on the Reddit maps) and callouts whose names match.
Prints each official marker's position on the Reddit map and its nearest callouts.
Usage: python -I tools/place_markers.py
"""
import json, math, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent / "mw4_callouts"

# Reddit-map pixel positions of the A/B/C squares (read by eye from the images).
FLAGS = {
    "coal": {"A": (335, 433), "B": (328, 338), "C": (360, 222)},
    "lithium": {"A": (392, 345), "B": (289, 242), "C": (175, 293)},
    "mumbai": {"A": (215, 353), "B": (372, 300), "C": (224, 246)},
    "munition": {"A": (420, 410), "B": (308, 258), "C": (210, 410)},
    "sentry": {"A": (352, 232), "B": (293, 323), "C": (239, 381)},
    "reactor-u92": {"A": (210, 369), "B": (300, 252), "C": (367, 168)},
    "rooftops": {"A": (142, 258), "B": (303, 360), "C": (442, 282)},
    "silkworm": {"A": (284, 333), "B": (271, 256), "C": (286, 186)},
    "transit-213": {"A": (210, 236), "B": (270, 298), "C": (345, 374)},
    "nautical": {},
}
# Official marker name -> Reddit callout name, only where the match is certain.
NAMES = {
    "coal": {n: n for n in ["Conveyor", "Foreman's Office", "Garage", "Smokestack", "Stockpiles", "Trucks"]},
    "lithium": {n: n for n in ["Back Gate", "Excavator", "Refinery", "Silos"]},
    "mumbai": {n: n for n in ["Apartments", "Hideout", "Market", "Market Entrance"]},
    "munition": {"Water Tower": "Water Tower", "Convoy": "Convoy", "Garage": "Garage", "Mural": "Mural",
                 "Research Room": "Research", "Missile Cache": "Cache"},
    "nautical": {"Front Deck": "Front Deck", "Passenger Cabin": "Passenger", "Rear Deck": "Rear Deck",
                 "Restaurant": "Restaurant", "Team 1 Spawn": "Stern", "Team 2 Spawn": "Bow"},
    "sentry": {"Barracks": "Barracks", "Control Center": "Control", "Driveway": "Driveway"},
    "reactor-u92": {"Transformers": "Transformers", "Statue": "Statue", "Loading Dock": "Dock", "Train Engine": "Train"},
    "rooftops": {"Center": "Center", "HVAC": "HVAC", "Parking Lot": "Parking Lot", "Patio": "Patio", "Skylight": "Skylights"},
    "silkworm": {"Apartment Alley": "Apt. Alley", "Basketball Court": "Court", "Convenience Store": "Store",
                 "Game Room": "Game Room", "Main Street": "Main Street"},
    "transit-213": {"Toilets": "Toilets", "Dumpster": "Dumpster", "Main Gate": "Gate"},
}


def reddit_spots():
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    out = {}
    for block in src.split('{ id: "')[1:]:
        mid = block.split('"', 1)[0]
        out[mid] = {n: (int(x), int(y)) for n, x, y in re.findall(r'\["([^"]+)",(\d+),(\d+),"', block)}
    return out


def fit(pairs):
    n = len(pairs)
    mx = sum(p for p, _ in pairs) / n
    my = sum(q for _, q in pairs) / n
    var = sum((p - mx) ** 2 for p, _ in pairs)
    a = sum((p - mx) * (q - my) for p, q in pairs) / var
    return a, my - a * mx


def main():
    official = json.loads((ROOT / "official_markers.json").read_text(encoding="utf-8"))["maps"]
    spots = reddit_spots()
    for mid, markers in official.items():
        rs = spots[mid]
        anchors = []
        for name, x, y, _ in markers:
            if x is None:
                continue
            if name.startswith("Dom ") and name[-1] in FLAGS[mid]:
                anchors.append(((x, y), FLAGS[mid][name[-1]], name))
            elif name in NAMES[mid]:
                anchors.append(((x, y), rs[NAMES[mid][name]], name))
        ax, bx = fit([(o[0], r[0]) for o, r, _ in anchors])
        ay, by = fit([(o[1], r[1]) for o, r, _ in anchors])
        res = [math.dist((ax * o[0] + bx, ay * o[1] + by), r) for o, r, _ in anchors]
        print(f"\n## {mid}  scale x{ax:.3f} y{ay:.3f}  anchors {len(anchors)}  mean residual {sum(res)/len(res):.0f}px  max {max(res):.0f}px")
        for name, x, y, f in markers:
            if x is None:
                print(f"  {name:16s} (no position)  {f}")
                continue
            px, py = ax * x + bx, ay * y + by
            near = sorted(rs.items(), key=lambda kv: math.dist(kv[1], (px, py)))[:3]
            near_s = ", ".join(f"{n} {math.dist(p, (px, py)):.0f}" for n, p in near)
            print(f"  {name:16s} -> ({px:.0f},{py:.0f})  nearest: {near_s}")


if __name__ == "__main__":
    main()
