# Locations and lighting

## Sets
`film.set(key, light="kit"|"sunset"|"night"|"none", keep_floor=True, extend=False, builder=None)`

| key | set | what's there | marks (Entry → Destination) |
|---|---|---|---|
| village | Copperbank Village | two cottages, gardens, winding river, timber bridge (deck y -1.86, x -3.6…3.2, z .115), turning mill wheel | (-3.7,-1.92) → (3.85,-1.92) |
| cavern | Glassroot Cavern | blue pool, crystal clusters, lantern boardwalk, prospector's dock | (.6,-6.49) → (.6,4.6) |
| ridge | Cinderwatch Ridge | lava gorge, stone crossing, checkpoint, copper-topped beacon tower (stairs up from y≈-.8) | (-3.5,-2.08) → (5.05,-1.0) |
| frostbell | Frostbell Station | snowy peaks, frozen creek, chalet, moving cable car (`CTRL | Cable car` Travel 0–1) | (-3.6,-2.04) → (5.39,1.22) |
| archive | Sunken Archive | sandstone causeway, flooded galleries, luminous index hall | (0,-4.4) → (0,4.91) |

`st.mark("Entry")`. Preview: `kit/expanded/Copperwild - Location Gallery.jpg`.
Controls: `CTRL | Mill wheel` custom prop `Rotation` (degrees; Poppy keyed 0 → -3600 over the film, LINEAR),
`CTRL | Cable car` `Travel`.

- Each set is its own Blender scene; a film can cut between them (The Relay). Characters are linked to the set
  they're cast in; `film.appear(name, other_set)` links them into another.
- The sets are dioramas with cut-away edges. Wide shots in the village: `extend=True` adds a valley (grass, river,
  hills, a pine belt, four cottages). Elsewhere frame the edges out or build more set.
- Extra rooms: build far away in the same scene (Poppy's vault at x=200) with your own builder, or a separate scene
  via `film.set("vault", builder="my_sets.vault")` returning a scene.
- `keep_floor=False` removes the kit's huge cyclorama plane under the set.

## Light
| look | what | from |
|---|---|---|
| kit | each set's own sun + coloured area bounces, flat sky colour | The Relay (late-morning village, violet/cyan cavern, ash + copper ridge) |
| sunset | low warm sun from WNW (3.2 W/m², 1/.62/.36, 3° angle), cool sky fill (.55, 40°), gradient sky (plum ground → orange horizon → indigo), square emissive voxel sun at (-210, 121, 60) | The Last Poppy |
| night | the sunset rig keyed to night: night ramp, moonlight 2.8, stars 3.0 | Poppy's ending |
| torch interior | `sets.torch(coll, name, pos)` 420 W warm points, 5 per room | Poppy's vault |
| prop glow | `fx.glow_light` 30–63 W, 1/.57/.21 | The Relay's signal |

Day → night over a scene: `sets.key_sky(frame, st.sky, night, sun_e, sky_s, moon_e, star_e, sun_z)` at a handful
of frames; the voxel sun sinks (sun_z) as its light drops (values in the `key_sky` docstring). Move the moonlight so it
rims the subject from the camera side for the last shot (Poppy aimed it per shot).

Colour: AgX, look "AgX - Medium High Contrast" (both films). Cycles 32 spp + GPU OpenImageDenoise; EEVEE for The
Relay's look (12–16 samples, motion blur .28).
