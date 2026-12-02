# MW4 callout photos (in-game)

Matches between the Reddit callout maps (`CALLOUTS.md`) and real in-game photos found online.
Built map by map. Photos are linked, not downloaded.

## Sources

- **Official** = callofduty.com interactive tac map, one photo per official POI callout.
  Page: `https://www.callofduty.com/guides/modernwarfare4/multiplayer-maps/launch/<map>`
  Photo URL pattern: `https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/guides/games/mw4/tac-map/<map>/MW4_<Map>_<Name>.webp`
  (only the Stockpiles URL was seen loading; the other names follow the same pattern but are not yet checked).
- **GamesAtlas** = gamesatlas.com map page gallery, same official callouts, 1080p, with a GamesAtlas watermark.
  Pattern: `https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-<map>-<name>-1080.jpg`
- Not usable: mw4stats.com (invents its own zone names), metaradar.gg (HTTP 503), mw4meta.com (DNS fail),
  callofduty.fandom.com (HTTP 402).

Key finding: the official game only names **6 callouts per map** (Coal). The Reddit maps add community
callouts (10 more on Coal) that have no labelled photo anywhere found so far.

---

## 1. Coal

Official callouts (all 6 checked by eye in Chrome, 2026-12-02):

| Callout | Reddit grid | Photo | What the photo shows |
|---|---|---|---|
| Stockpiles | D4–D5 (W of center) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-stockpiles-1080.jpg) · [Official](https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/guides/games/mw4/tac-map/coal/MW4_Coal_Stockpiles.webp) | Indoors under a concrete plant building. A big slope of black coal in the middle. Red "no entry" sign on a square pillar. Conveyor beams and pipes overhead. Bright doorway to outside on the left. |
| Trucks | F5 (S of B) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-trucks-1080.jpg) | Outdoors on a muddy road with tire ruts and puddles. Two olive-green military trucks (front one is tilted). Grey corrugated metal shed on the left. Dark wooden trestle legs on the right. Snowy mountains behind. |
| Conveyor | E5–F5 (B flag) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-conveyor-1080.jpg) | Long, dark wooden gallery (covered conveyor). Rail track along the wooden floor. Windows on the left wall. Plywood board and wooden crates at the far end. |
| Foreman's Office | E7 (far S) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-foremans-office-1080.jpg) | Small one-storey white-washed brick house with a rusty red metal gable roof. Door with concrete steps on the right side. Muddy tire tracks and coal dirt around it. Seen from above. |
| Garage | G3–G4 (C flag) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-garage-1080.jpg) | Big industrial hall, seen from a stair railing above. Flatbed trailer with a coal bin. Stacked rusty brown containers. A coal bin under a white tarp. High windows on the back wall. |
| Smokestack | E3 (N-center) | [GamesAtlas](https://www.gamesatlas.com/igallery/call-of-duty-modern-warfare-4-27/mw4-coal-smokestack-1080.jpg) | Outdoors. A huge fallen brick smokestack lying on a coal heap (you can see inside the round tube). Yellow excavator behind it. Concrete plant building. River / flood plain and snowy mountains in the background. |

The official tac-map marker positions match the Reddit map: Smokestack north-center, Garage north-east,
Stockpiles west, Conveyor center, Trucks south of center.

Community callouts with **no photo found**: Kitchen, Monument, Trench, Barrels, Service Road, Graffiti,
Overpass, Under Structure, Sorting, Blue Conveyor.
(Under Structure and Sorting are named as Hardpoint zones on GamesAtlas, but it has no photo of them.)

---

## 2–10. Other maps (added 2026-12-02)

All photos are GamesAtlas 1920×1080 copies saved in `photos/`. Full descriptions are in the `MAPS` data
in `index.html`. Matches were made by looking at each photo against the callout map. Confidence is
high unless marked. "Spawn view" = a spawn photo with no exact callout spot.

| Map | Callout → photo file (confidence) |
|---|---|
| Lithium | Back Gate → cod-mw4-lithium-1 (low) · Lab → lithium-2 (low) · Silos → lithium-3 · Excavator → lithium-4 (medium) · Refinery → lithium-5 (medium). Official tac-map POIs: Back Gate, Excavator, Refinery, Silos. Source photos are unnamed. |
| Mumbai | Market Entrance → spawn-2 (medium) · Apartments → apartments · Hideout → hideout · Market → market · Slums (south) → slums (low) · Spawn view → spawn-1 (Apartments plaza) |
| Munition | Cache → missile-cache · Mural → mural · Research → research-room (medium) · Water Tower → water-tower (medium) · Convoy → convoy (medium) · Garage → garage · Spawn views → spawn-1 (east gate), spawn-2 (rail lane, low) |
| Nautical | Passenger → passenger-cabin (medium) · Rear Deck → rear-deck · Restaurant → restaurant · Front Deck → front-deck · Spawn views → spawn-1, spawn-2 (vehicle decks, not placed as Stern/Bow) |
| Sentry | Driveway → driveway (medium) · Fuel → fuel-depot · Generators → generator · Main Gate → spawn-1 (medium) · Barracks → barracks · Control → control-center · Spawn view → spawn-2 (outside Barracks) |
| Reactor U92 | Train → spawn-1 · Statue → statue · Blue Cars → train-cars · Transformers → transformers · Dock → loading-dock (medium) · Decontamination → reactor-hall (medium; photo shows a hazmat locker room, not the reactor) |
| Rooftops | Graffiti → spawn-2 (medium) · Center → center (medium) · HVAC → hvac (medium) · Parking Lot → parking-lot · Patio → patio · Skylights → skylight |
| Silkworm | Main Street → main-street · Parking Lot → spawn-1 (medium) · Apt. Alley → apartment-alley · Court → basketball-court (low; court not in view) · Store → convenience-store · Game Room → game-room |
| Transit 213 | Repair Shop → repair-shop (medium) · Toilets → toilets (medium) · Green → center-lot · Dumpster → dumpster (medium) · Gate → main-gate (low; could be Blue) · Spawn view → spawn-1 (storage building, low) |

File names above drop the `mw4-<map>-` prefix and `-1080.jpg` suffix.

---

## Round 2: official tac-map marker photos (2026-12-02)

The callofduty.com tac maps carry a photo for EVERY marker (team spawns, Domination flags, Hardpoints,
S&D sites), each with official x/y coordinates. All markers are saved in `official_markers.json`.
`tools/place_markers.py` fits each official map onto the community callout map (anchors: A/B/C flags and
same-name callouts; typical error 10–25 px) and lists the nearest callout for every marker. Each proposal
was then checked by eye. Used photos are in `photos/official/` (resized to 1920 px wide).

Result: 91 of 142 pinned callouts have a photo (was 55).

Corrections the coordinates forced:
- Sentry "Fuel Depot" photo → **Depot** (east wall), not Fuel.
- Transit 213 official "Repair Shop" photo → **Apartments** (south-east). Community "Repair Shop" has no photo now.
- Reactor U92 "Reactor Hall" (hazmat locker room) → kept as an extra view; Reactor gets the reactor-pool HP 1 photo.
- Lithium: official named photos replace the unnamed GamesAtlas guesses (GA lithium-2 was the Refinery interior, not Lab).
- Nautical HP 1 is the convenience store → **Store**. Spawn photos confirmed as Stern (west) and Bow (east).
- Rejected: Munition S&D A (shows the missile cache, not Side Road).

Added (official marker → callout, confidence high unless marked):
Coal: Under Structure ← HP4 (med), Sorting ← HP5 (med), Blue Conveyor ← Dom A (med), Monument ← spawn 1.
Lithium: Back Gate, Excavator, Refinery, Silos (named), Lab ← HP3, Packing ← HP2 (med), Warehouse ← HP4 (med), Ramp ← Dom A (low).
Mumbai: Market Street ← HP4 (med), Slums (north) ← S&D B (med), Main Street ← Dom A (med).
Munition: Skybridge ← HP4 (med), Courtyard ← HP5 (low), Gate ← HP3.
Nautical: Store ← HP1, Burn Box ← S&D B (low), Stern/Bow ← GA spawn photos (med).
Sentry: Depot ← Fuel Depot (med), Utility ← HP5 (med), Dome ← HP3 (med), Catwalks ← S&D B (med).
Reactor U92: Reactor ← HP1 (med), Pump Station ← Dom A, Admin ← Dom C, Waste Treatment ← HP2 (med).
Rooftops: Laundry ← HP1, Fans ← HP2, Greenhouse ← HP3, Pigeon ← HP6, Construction ← S&D A (med).
Silkworm: Subway ← Dom B, Yellow Brick Rd. ← Dom A (low), Pillars ← Dom C (low).
Transit 213: Gas ← spawn 1 (low), Luggage ← HP5, Red ← HP2 (low), Yellow ← HP4, Blue ← HP3 (med), Apartments ← Repair Shop (med).

Still no photo (51): Coal Kitchen, Trench, Barrels, Service Road, Graffiti, Overpass · Lithium Pit, Catwalk,
Runoff, Tarps, Tunnel, Overpass, Power Station, Main Road, Alley · Mumbai Train, Sneaky Pipe, Alley ·
Munition Decontamination, Monitors, Ladder, War Room, Crane, Hangers, Main Road, Side Road, Load Dock ·
Nautical Observation, Corridor, Elevator, Drip Room · Sentry Shed, Medical, Fuel, Garage, Substation ·
Reactor U92 Entrance, Control Room, Big Door, Maintanence, Decontamination · Rooftops Electrical, Platform,
Scaffolds, Catwalks, Storage, Water Tower, Boiler, Tower · Silkworm Dumpster · Transit 213 Repair Shop.

Web search for these (dexerto, codmw4.wiki, game8, rankkd, mw4.buzz, Steam, YouTube) found no labelled photos.
Weak leads only, not added (third-party guide screenshots, unverified):
- mobalytics.gg Munition guide: "Sneaky ladder" image (Ladder, medium).
- mobalytics.gg Nautical guide: Front Deck image showing the Observation Room window (Observation, low).
- mobalytics.gg Sentry guide: "Hardpoint 4 near C flag" garage image (Garage, low–medium).
Videos with whole-map callout segments (no per-callout timestamps):
- https://www.youtube.com/watch?v=mph1d7T_myQ (Coal 00:57, Lithium 02:41, Silkworm 04:21, Sentry 06:45, Rooftops 09:19, Reactor 12:13, Munition 13:57, Mumbai 16:30)
- https://www.youtube.com/watch?v=_FdFdbdwNJk (Coal 0:13, Mumbai 4:51, Munition 6:32, Reactor 9:29, Rooftops 11:52, Silkworm 15:16)

---

## Round 3: Mobalytics gameplay screenshots (2026-12-02)

Key finding: in-game screenshots show the player's current location name on the HUD, next to the compass.
Those HUD names match the community callouts (War Room, Main Road, Sky Bridge, Shed, Pit, Corridor...),
so the Reddit callouts are the game's own location names. Any gameplay frame can be labelled by its HUD.

Mobalytics guides exist only for Lithium, Munition, Nautical, Sentry, Transit 213 (others 404).
Each screenshot's HUD name was read; saved copies are in `photos/moba/` (source: the map's guide page).

Added (HUD name → callout): Lithium Pit, Power Station, Runoff ("Runoff Area"), Main Road ("Road", medium) ·
Munition War Room, Main Road, Load Dock ("Loading Dock") · Nautical Corridor, plus extra views Storage Room
and Rear Starboard (HUD names not on the community map) · Sentry Shed, Garage, Fuel ("Fuel Truck", medium) ·
Transit 213 Repair Shop.

Corrections: Transit official north-east spawn photo shows the Repair Shop storage building, so the "Gas"
guess was removed (Gas has no photo). Sentry Catwalks dropped to low: a shot at that bomb site reads "Generator".
HUD aliases seen: Munition Gate = "Side Gate", Cache = "Missile Cache", Sentry Control = "Control Center".

Coverage now 102 of 142. Still missing (40): Coal Kitchen, Trench, Barrels, Service Road, Graffiti, Overpass ·
Lithium Catwalk, Tarps, Tunnel, Overpass, Alley · Mumbai Train, Sneaky Pipe, Alley · Munition Decontamination,
Monitors, Ladder, Crane, Hangers, Side Road · Nautical Observation, Elevator, Drip Room · Sentry Medical,
Substation · Reactor U92 Entrance, Control Room, Big Door, Maintanence, Decontamination · Rooftops Electrical,
Platform, Scaffolds, Catwalks, Storage, Water Tower, Boiler, Tower · Silkworm Dumpster · Transit 213 Gas.
Next lever: gameplay video frames (HUD names label them), but YouTube loads at 144p in the browser and the
tested callout video shows minimap overviews, so it needs a higher-quality gameplay video.

Other Coal images (not callout photos):
- Official overview card: https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/guides/games/mw4/tac-map/coal/MW4-COAL-001.webp
- Official overhead base map: https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/guides/games/mw4/tac-map/coal/MW4_MP_Coal_BASE.webp
