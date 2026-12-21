# Ratios: 9:16, 16:9 and anything else

`film.json`: `"aspects": ["9:16", "16:9", "4:5"]` (every delivery) and `"ref_aspect": "9:16"` (what the lenses are
planned for). Each ratio is built separately: `copperwild.py stills <project> --aspect all`, renders go to
`<render_dir>/<ratio>/frames`, blends to `<render_dir>/<slug>_<ratio>.blend`.

Named ratios: 9:16 (1080×1920), 16:9 (1920×1080), 4:5, 1:1, 4:3, 3:4, 2:3, 21:9 (2560×1080), 2.39:1, 1.85:1,
4k, 4k-9:16; or `"1440x1080"`, or any `"a:b"` (short side 1080).

## How a shot converts
Lens = mm on a 36 mm sensor fitted horizontally, at `ref_aspect`. For another ratio `lens_for()` blends two
strategies by `fit` (0 = keep the shot's height: tight; 1 = keep its width: more above/below):
| from → to | default fit | 32 mm becomes | 36 mm becomes |
|---|---|---|---|
| 9:16 → 16:9 | 0.8 | 25.4 mm | — |
| 16:9 → 9:16 | 0.55 | — | 60.4 mm |
| 9:16 → 4:5 | 0.8 | 25.5 mm | — |
| 9:16 → 1:1 | 0.8 | 22.0 mm | — |

Then fix the shot per ratio (`reframe=` on `cut.camera` / `cut.follow`), most specific key wins:
`"portrait" | "square" | "landscape"` then the exact ratio string. Overrides: `fit`, `lens_k`, `dpos`, `dtarget`,
`keys`, `shift` (lens shift x, y), `dof`, `fstop`, `skip`.

## What to change per ratio (from the template and The Last Poppy)
- **Vertical (9:16, 4:5)**: one subject per frame or a stacked composition (foreground figure + background figure),
  run-at-lens and low hero shots work best; two-shots need the characters closer to the camera axis or a wider lens;
  keep faces in the upper-middle third and captions at 69 % height clear of the Reels UI (bottom 20 %, right edge).
- **Landscape (16:9, 21:9)**: side two-shots, trucking crossings, wide geography; pull trucks back (`dpos` -0.4 in y)
  so runners have lead room; watch the diorama edges (village `extend=True`).
- **Square**: like vertical but the bottom caption zone is at 80 %.
- Don't convert a 16:9 film to 9:16 after the fact: The Last Poppy switched ratios mid-production and every camera
  had to be reframed. Decide the deliveries first, then check every ratio's contact sheet.
- If a ratio needs a different shot, use `"keys"` for a new move, or `"skip": True` and extend the neighbours.
