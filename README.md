# MW4 Callout Atlas

A clickable atlas of the Call of Duty: Modern Warfare 4 core 6v6 maps. Pick a map, click a callout, and see
where it is plus an in-game photo of the spot.

- 10 maps: Coal, Lithium, Mumbai, Munition, Nautical, Sentry, Reactor U92, Rooftops, Silkworm, Transit 213.
- 142 community callouts, 102 with an in-game photo (as of 2026-12-02).
- Search any callout across all maps, filter to callouts with photos, open photos full screen.

**Live site:** https://emad4770.github.io/mw4-callout-atlas/

## Run it locally

Open `mw4_callouts/index.html` through a local web server (the page loads its images by relative path):

```
python -m http.server 8766 --directory mw4_callouts
```

Then open http://localhost:8766.

## What's in here

| Path | What it is |
|---|---|
| `mw4_callouts/index.html` | The atlas page. All map, callout and photo data is in its `MAPS` array. |
| `mw4_callouts/CALLOUTS.md` | Every callout per map with grid square, position notes and A/B/C flags. |
| `mw4_callouts/PHOTOS.md` | How each photo was matched, confidence, corrections, and what is still missing. |
| `mw4_callouts/official_markers.json` | All markers from the official callofduty.com tac maps, with coordinates and photo URLs. |
| `tools/place_markers.py` | Fits the official tac-map coordinates onto the callout maps and lists the nearest callout per marker. |
| `mw4_callouts/images/` | The community callout maps (one per map). |
| `mw4_callouts/photos/` | In-game photos: GamesAtlas gallery, `official/` tac-map photos, `moba/` gameplay screenshots. |

## How photos were matched

1. Official names from the callofduty.com tac maps and the GamesAtlas gallery.
2. Every official tac-map marker (spawns, Domination flags, Hardpoints, S&D sites) placed onto the callout
   map with `tools/place_markers.py`, then checked by eye.
3. Gameplay screenshots from Mobalytics map guides. The in-game HUD shows the player's location name, and
   those names match the community callouts, so each screenshot is placed by the game's own label.

## Sources and credit

- Callout maps: Reddit post "Map callouts - all 6v6 maps" (r/modernwarfare4).
- Photos: Activision's official MW4 tac-map guides (callofduty.com), GamesAtlas, and Mobalytics map guides.
  Each photo in the atlas links back to its source. All game imagery belongs to its owners; this repo is a
  personal reference.
