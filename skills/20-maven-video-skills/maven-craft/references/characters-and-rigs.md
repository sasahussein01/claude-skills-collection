# Characters, rigs, costumes

## The roster (all build from code, each call = a new independent rig)
| group | names |
|---|---|
| founders (Voxel Story Kit) | Nori mapmaker, Brin builder, Iona herbalist, Kade lantern keeper, Pip moss golem |
| expedition | Vale, Cora, Soren, Mira, Jun (pack fox) |
| artisans | Tavi, Ada, Rumi, Fenn, Luma |
| villains | Vesper, Cinder Regent, Rime Warden, Mire Broker, Null |
| monsters (custom rigs) | Ironmaw, Bogjaw (quadruped, jaw, tail), Hollow Antler, Shardback (6 legs), Rift Wraith (floating) |
| The Last Poppy | `extra:lia`, `extra:player`, `extra:golem` |

Sheet of everyone: `copperwild.py lineup --names all` (writes `%TEMP%/copperwild-lineup/render/lineup.png`).
Gallery images: `kit/expanded/Copperwild - Cast Gallery.jpg`, `kit/expanded/monster-villains/Monster Villains - Gallery.jpg`.

## Rigs
Humanoids: 7 bones — Root (lift), Torso, Head, Arm.L/R, Leg.L/R — rigid voxel parts weighted 100 % to one bone
("Rigid voxel weights" armature modifier). Scale: kit humans are built at 0.52 (≈1.8 units tall). Monsters keep
their own bones (`toon.bones` lists them; e.g. Ironmaw has Forearm.L/R, Bogjaw Jaw/Tail…). Every monster also
ships a 2.5 s loopable `"<Name> · Idle"` action in the file; key their bones with `key_pose` like any rig.
The Expanded Kit's motion bank (Idle/Walk/Run/Jump actions) is baked by `motion.cycle(rig, kind, f0, f1)`.

## cast.json recipes
```json
{
  "Nori": {},
  "Brin": {"hide": ["Hand prop"]},
  "Bram": {"from": "Brin", "role": "Bell ringer", "recolor": {"coat": "a33c3c", "trim": "e8c87a"},
           "pieces": [{"at": [0.18, -0.345, 2.08], "size": [0.2, 0.05, 1.0], "mat": "trim", "bone": "Torso"}]},
  "Ironmaw Jr": {"from": "Ironmaw", "scale": 0.6, "recolor": {"seams": "6fd3ff", "core": "b8f0ff"}},
  "Sami": {"from": "custom", "role": "Lamp maker",
           "colors": {"skin": "b8825f", "hair": "1f1a1c", "jacket": "2f6d5a", "trim": "e2b14a", "trousers": "3a3f4a", "boots": "5b3f30"},
           "dims": [1.0, 1.0, 1.05], "hair": {"bangs": [[-0.35, 3.45, 0.30], [0.05, 3.47, 0.30], [0.40, 3.44, 0.26]]},
           "collar": "trim", "belt": ["boots", "trim"],
           "pieces": [{"at": [0, -0.37, 2.0], "size": [0.7, 0.05, 0.8], "mat": "hex:d8c8a0", "bone": "Torso"}],
           "held": {"name": "Lamp", "side": "R", "pieces": [{"at": [0, -0.2, 1.25], "size": [0.3, 0.3, 0.36], "mat": "hex:ffc46b"}]}},
  "Golem": {"from": "extra:golem"},
  "Smith": {"from": "python:my_cast.build_smith"}
}
```
All of these were rendered in a lineup on 2026-12-01 (duplicates, recolours, pieces, custom, monster copy).

- **Duplicate**: `"from": "<roster name>"` builds a fresh copy and renames everything (`Bram | Rig`, `Bram | Character`),
  so both characters animate independently in the same shot.
- **Recolor**: each key matches material names on that character (case-insensitive substring: skin, hair, coat,
  jacket, trim, trousers, boots, or any word like "seams", "helmet"); copies are made, the original keeps its colours.
  List the names: `cw.cast.materials(toon)`.
- **Costume pieces**: boxes in the character's raw space (feet z=0, head top ~3.6, face at y=-0.54, +x = its left,
  shoulder z≈2.4, belt z≈1.72, hand z≈1.25–1.5 at x=±0.72), `"bone"` decides what moves them; `"mat"` = colour key,
  a material-name word, or `"hex:rrggbb"`.
- **Hide parts**: `"hide": ["Hand prop"]` (founders' built-in props), or the prop name for expansion characters.
- **Custom humanoid**: `"from": "custom"` uses the expansion's Character body (eyes, brows, mouth, hair line) +
  your colours, proportions (`dims` w/d/h multipliers), collar/belt/pack, pieces and a held prop.
- **Custom creature / new bone layout**: write `def build_x(parent, name, spec)` in the project, use
  `cw.cast.make_rig(group, name, stretch, bones)` + `cw.kitlib.Blocks(stretch)` boxes with a bone each
  (`extras.build_golem` is the worked example: custom proportions, flash-able materials, emissive eyes) and return
  `cw.cast.Toon(name, rig, group, stretch, "custom")`.
- **Scale**: `"scale"` scales the rig object (children follow); walk strides scale with it.

## Editing in Blender
Open `<render_dir>/<slug>_<ratio>.blend`: every character is a collection `Name - Role` with `Name | Rig`. Pose Mode
on the rig; Dope Sheet shows the keys from shots.py. Copy numbers you like back into shots.py — the next build
replaces the file. To make a character a permanent kit asset, add it to `cast.json` (or a python builder).
To change the kit itself, copy `kit/` first: `build_kit.py` / `build_expansion.py` save their `.blend` next to themselves.
