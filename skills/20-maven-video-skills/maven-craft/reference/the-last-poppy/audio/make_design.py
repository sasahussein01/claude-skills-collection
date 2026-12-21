"""Writes audio/sounddesign.json for The Last Poppy (real recordings only; see SOUND_BRIEF.md)."""
import json
from pathlib import Path

A = "audio/assets"
D = {
    "_doc": "The Last Poppy soundtrack: one licensed piano track (Mixkit 'Silent Descent') edited at bar lines, real Mixkit foley/effects on the picture's cue frames (out/cues.json, exported by film/build.py), real ambience beds. No narration.",
    "duration": 150.0,
    "cues": "out/cues.json",
    "samples": {},
    "slices": {},
    "pools": {},
    "rules": [],
    "place": [],
    "ambience": [],
}
S, SL, P, R = D["samples"], D["slices"], D["pools"], D["rules"]


def smp(name, file, **kw):
    S[name] = {"file": f"{A}/{file}", **kw}
    return name


# ---------------- slices (footsteps, jingles, clinks)
SL["ft.grass"] = {"pick": [1, 2, 4, 5, 6, 7], "file": f"{A}/foley/mk-1921_walking-on-grass.wav", "min_gap": .3, "len": .34, "gate_db": -14,
                  "mono": True, "norm_peak_db": -6, "fade_out": .05}
SL["ft.run"] = {"file": f"{A}/foley/mk-1232_running-through-forest.wav", "min_gap": .14, "len": .2, "gate_db": -12,
                "mono": True, "norm_peak_db": -6, "fade_out": .04, "max": 16}
SL["ft.wood"] = {"pick": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], "file": f"{A}/foley/mk-1269_walking-on-stones-loop.wav", "min_gap": .25, "len": .3, "gate_db": -12,
                 "mono": True, "norm_peak_db": -6, "fade_out": .05, "eq": {"lp": 2600, "lowshelf": [250, 4]}}
SL["ft.tunnel"] = {"pick": [1, 4, 5, 6, 7], "file": f"{A}/foley/mk-543_footsteps-tunnel-loop.wav", "min_gap": .3, "len": .55, "gate_db": -12,
                   "mono": True, "norm_peak_db": -6, "fade_out": .15}
SL["mt.jingle"] = {"pick": [0, 1, 2, 3, 4, 5, 6, 7], "file": f"{A}/foley/mk-853_wrench-metal-noises.wav", "min_gap": .15, "len": .22, "gate_db": -16,
                   "mono": True, "norm_peak_db": -6, "fade_out": .06, "eq": {"hp": 1800}}
SL["mt.bar"] = {"pick": [0, 1, 3, 4], "file": f"{A}/foley/mk-3138_metal-bar-movement-hits.wav", "min_gap": .12, "len": .25, "gate_db": -14,
                "mono": True, "norm_peak_db": -6, "fade_out": .08}
SL["co.coins"] = {"pick": [0, 1, 2, 5], "file": f"{A}/foley/mk-1993_clinking-coins.wav", "min_gap": .1, "len": .3, "gate_db": -14,
                  "mono": True, "norm_peak_db": -6, "fade_out": .08}

# ---------------- one-shots
smp("land.heavy", "foley/mk-1922_heavy-grass-step.wav", mono=True, norm_peak_db=-6, fade_out=.1)
smp("golem.step", "foley/mk-1974_giant-monster-footstep.wav", end=1.6, norm_peak_db=-6, fade_out=.4, pitch=-2)
smp("creak.lever", "foley/mk-198_furnace-door-lever.wav", mono=True, norm_peak_db=-6, fade_out=.15, pitch=-5)
smp("creak.vault", "foley/mk-3186_opening-metal-vault.wav", mono=True, norm_peak_db=-6, fade_out=.3, pitch=-4)
smp("chest.open", "foley/mk-190_scary-wooden-door-opening.wav", end=2.2, norm_peak_db=-6, fade_out=.3, pitch=1)
smp("chest.shut", "foley/mk-2182_wood-hard-hit.wav", mono=True, norm_peak_db=-6, pitch=-5, fade_out=.1)
smp("wood.hit", "foley/mk-2182_wood-hard-hit.wav", mono=True, norm_peak_db=-6, fade_out=.1)
smp("sand.fall", "foley/mk-2498_body-fall-sand.wav", mono=True, norm_peak_db=-6, fade_out=.1)
smp("stone.crumble", "fx/mk-1272_small-stone-avalanche.wav", start=0.0, end=.45, norm_peak_db=-6, fade_out=.15)
smp("stone.debris", "fx/mk-403_stone-debris-falling.wav", start=0.0, end=1.2, norm_peak_db=-6, fade_out=.4)
smp("punch", "fx/mk-2155_strong-punch.wav", mono=True, end=.6, norm_peak_db=-6, pitch=-6, fade_out=.15)
smp("whoosh.sword", "fx/mk-2792_fast-sword-whoosh.wav", norm_peak_db=-6, fade_out=.1)
smp("whoosh.slash", "fx/mk-1476_sword-slash.wav", end=.9, norm_peak_db=-6, fade_out=.15)
smp("clang.heavy", "fx/mk-2797_sword-hits-heavy-metal.wav", norm_peak_db=-6, fade_out=.2, pitch=-3)
smp("clang.sword", "fx/mk-2794_heavy-sword-hit.wav", norm_peak_db=-6, fade_out=.2, pitch=-3)
smp("clang.armor", "fx/mk-2765_sword-strikes-armor.wav", norm_peak_db=-6, fade_out=.2, pitch=-4)
smp("clang.hammer", "fx/mk-833_metal-hammer-hit.wav", mono=True, norm_peak_db=-6, fade_out=.2, pitch=-7)
smp("clang.final", "fx/mk-2983_factory-hit-echo.wav", norm_peak_db=-6, fade_out=.5)
smp("clang.ring", "fx/mk-2609_whoosh-resonating-metal-hit.wav", start=.15, norm_peak_db=-6, fade_out=.8)
smp("crack", "fx/mk-2943_branch-break.wav", mono=True, norm_peak_db=-6, pitch=-6, fade_out=.15)
smp("crash.structure", "fx/mk-2958_collapsing-structure.wav", end=4.5, norm_peak_db=-6, fade_out=1.0)
smp("crash.stomp", "fx/mk-3057_apocalyptic-stomp.wav", end=1.6, norm_peak_db=-6, fade_out=.5)
smp("crash.robot", "fx/mk-1429_metal-robot-collapse.wav", start=.0, end=1.4, norm_peak_db=-6, fade_out=.4, pitch=-3)
smp("poof", "fx/mk-3082_magic-sparkle-poof.wav", end=1.6, norm_peak_db=-6, fade_out=.5, pitch=-2)
smp("shimmer", "fx/mk-3083_magic-sparkle-touch.wav", norm_peak_db=-6, fade_out=.6)
smp("pop", "fx/mk-2356_dry-pop.wav", mono=True, norm_peak_db=-6)
smp("swish", "fx/mk-1461_short-wind-swoosh.wav", end=1.0, norm_peak_db=-6, fade_out=.3)

P["grass"] = ["ft.grass#*"]
P["run"] = ["ft.run#*"]
P["wood"] = ["ft.wood#*"]
P["tunnel"] = ["ft.tunnel#*"]
P["jingle"] = ["mt.jingle#*"]
P["bar"] = ["mt.bar#*"]
P["coins"] = ["co.coins#*"]
for n in ("land.heavy", "golem.step", "chest.open", "chest.shut", "wood.hit", "sand.fall", "stone.crumble",
          "stone.debris", "punch", "clang.hammer", "clang.final", "clang.ring", "crack", "crash.structure",
          "crash.stomp", "crash.robot", "poof", "shimmer", "pop", "swish"):
    P[n] = [n]
P["creak"] = ["creak.lever", "creak.vault"]
P["whoosh"] = ["whoosh.sword", "whoosh.slash"]
P["clang"] = ["clang.heavy", "clang.sword", "clang.armor"]


def rule(name, pool, match, gain, **kw):
    R.append({"name": name, "pool": pool, "match": match, "gain_db": gain, "pan": 0.0, **kw})


# footsteps
rule("st.lia.run", "run", {"kind": "step", "variant": "lia-run-grass"}, -14, pitch=[3, 4.5], jitter_db=1.5)
rule("st.lia.walk", "grass", {"kind": "step", "variant": "lia-walk-grass"}, -19, pitch=[3, 4], jitter_db=1.5)
rule("st.lia.hop", "grass", {"kind": "step", "variant": "lia-hop-grass"}, -17, pitch=[3, 4])
rule("st.pl.grass", "grass", {"kind": "step", "variant": "player-walk-grass"}, -12, pitch=[-1.5, -.5], jitter_db=1.5)
rule("st.pl.wood", "wood", {"kind": "step", "variant": "player-walk-wood"}, -10, pitch=[-1, 0], jitter_db=1.5)
rule("st.pl.stone", "tunnel", {"kind": "step", "variant": "player-walk-stone"}, -10, pitch=[-1, 0], jitter_db=1.5)
rule("st.pl.armor", "jingle", {"kind": "step", "id": "(?i)^player:(step|land)"}, -27, pitch=[-1, 1], jitter_db=2, no_cue=True)
rule("st.pl.land", "land.heavy", {"kind": "step", "id": "^player:land"}, -9, weight_db=3)
rule("st.golem", "golem.step", {"kind": "step", "variant": "golem-stomp-grass"}, -4)
rule("st.golem.iron", "clang.hammer", {"kind": "step", "variant": "golem-stomp-grass"}, -24, no_cue=True)
# golem / chest creaks
rule("creak.golem", "creak", {"kind": "creak", "id": "^golem"}, -17, weight_db=4, pitch=[-1, 1], align="start", qa_ok="a creak is a sustained movement sound: it starts on the move and peaks inside it")
rule("creak.chest", "chest.open", {"kind": "creak", "variant": "chest"}, -14, align="start", qa_ok="the hinge creak starts as the lid starts to lift")
# small foley
rule("rustle", "grass", {"kind": "rustle"}, -26, pitch=[5, 7], eq_note="soft leaf/cloth rustle from a grass step, pitched up")
rule("clink.ingot", "bar", {"kind": "clink", "id": "^ingot:(press|knocked)"}, -10, pitch=[2, 3])
rule("clink.ground", "wood.hit", {"kind": "clink", "variant": "ground"}, -17, pitch=[3, 3])
rule("clink.ground2", "bar", {"kind": "clink", "variant": "ground"}, -18, no_cue=True)
rule("clink.pile", "coins", {"kind": "clink", "variant": "pile"}, -14, pitch=[-4, -2], jitter_db=1.5)
rule("shimmer", "shimmer", {"kind": "shimmer"}, -14, align="peak")
rule("thud.soft", "sand.fall", {"kind": "thud", "variant": "soft"}, -18, weight_db=3)
rule("thud.stone", "punch", {"kind": "thud", "variant": "stone"}, -5, pitch=[-1.5, 1.0], jitter_db=1.5)
rule("thud.stone.debris", "stone.debris", {"kind": "thud", "variant": "stone"}, -21, no_cue=True, pitch=[-2, 1])
rule("thud.chest", "chest.shut", {"kind": "thud", "variant": "chest"}, -8)
rule("place.stone", "wood.hit", {"kind": "putblock", "variant": "stone"}, -11, pitch=[-8, -7])
rule("place.stone2", "stone.crumble", {"kind": "putblock", "variant": "stone"}, -22, no_cue=True)
rule("place.dirt", "land.heavy", {"kind": "putblock", "variant": "dirt"}, -10, pitch=[-2, -1])
rule("place.dirt2", "sand.fall", {"kind": "putblock", "variant": "dirt"}, -20, no_cue=True, pitch=[-2, 1])
rule("place.pumpkin", "wood.hit", {"kind": "putblock", "variant": "pumpkin"}, -12, pitch=[-4, -4])
# the fight
rule("swing", "whoosh", {"kind": "swing"}, -10, weight_db=3, align="peak", offset=.02)
rule("clang", "clang", {"kind": "clang", "id": "^golem:hit"}, -9, weight_db=3, pitch=[-1, 1])
rule("clang.body", "clang.hammer", {"kind": "clang", "id": "^golem:hit"}, -17, weight_db=3, no_cue=True)
rule("clang.final", "clang.final", {"kind": "clang", "id": "final"}, -5)
rule("clang.final.ring", "clang.ring", {"kind": "clang", "id": "final"}, -12, no_cue=True)
rule("crack", "crack", {"kind": "crack"}, -15, weight_db=3)
rule("crash", "crash.structure", {"kind": "crash"}, -8)
rule("crash.stomp", "crash.stomp", {"kind": "crash"}, -9, no_cue=True)
rule("crash.robot", "crash.robot", {"kind": "crash"}, -14, no_cue=True)
rule("poof", "poof", {"kind": "poof"}, -15)
rule("pickup", "pop", {"kind": "pickup"}, -20, pitch=[5, 6], pitch_ramp=[0, 3])
rule("swish", "swish", {"kind": "swish"}, -20, align="peak")

# ---------------- ambience
D["ambience"] = [
    {"name": "am.river_birds", "file": f"{A}/ambience/mk-2473_birds-near-river.wav", "at": 0.0, "until": 63.0,
     "fade_in": 1.5, "fade_out": 2.5, "gain_db": -15, "width": .8,
     "auto": [[0, 0], [29.5, 0], [31.0, -4], [60.0, -4], [61.3, -12]],
     "_why": "evening by the river; birds thin out when the stranger arrives and go quiet at the first strike"},
    {"name": "am.breeze", "file": f"{A}/ambience/mk-2427_breeze-trees.wav", "at": 0.0, "until": 110.0,
     "fade_in": 1.0, "fade_out": .5, "gain_db": -22, "width": .9},
    {"name": "am.vault_hum", "file": f"{A}/ambience/mk-1177_deep-wind-hum.wav", "at": 110.0, "until": 121.0,
     "src_start": 20.0, "fade_in": .05, "fade_out": .3, "gain_db": -22, "eq": {"lp": 700}},
    {"name": "am.torches", "file": f"{A}/ambience/mk-1330_campfire-crackles.wav", "at": 110.0, "until": 121.0,
     "fade_in": .05, "fade_out": .3, "gain_db": -18, "width": .7},
    {"name": "am.breeze2", "file": f"{A}/ambience/mk-2427_breeze-trees.wav", "src_start": 2.0, "at": 121.0,
     "until": 150.0, "fade_in": .3, "fade_out": 2.0, "gain_db": -24, "width": .9},
    {"name": "am.crickets", "file": f"{A}/ambience/mk-2416_crickets-night.wav", "at": 121.0, "until": 150.0,
     "fade_in": 1.0, "fade_out": 2.0, "gain_db": -24, "width": .8,
     "auto": [[121, -4], [136, -4], [143, 0]]},
    {"name": "am.owl", "file": f"{A}/ambience/mk-2466_owl-forest.wav", "src_start": 0.0, "at": 137.0,
     "until": 150.0, "fade_in": 2.0, "fade_out": 2.0, "gain_db": -24, "width": .8},
]

# ---------------- music: one track, three segments at bar lines (140.007 BPM grid, downbeats 0.932 + 1.7142 n)
D["music"] = {
    "file": f"{A}/music/mk-music-614_silent-descent.mp3",
    "src_bpm": 140.007, "target_bpm": 140.007, "stretch": "none", "gain_db": 0.0,
    "segments": [
        {"label": "bars 4-56: quiet intro under Part 1, the build under the arrival; src bar 40 (69.50, the loud entry) lands on the first strike at 61.3",
         "src_from": 8.2, "src_to": 96.93, "at": 0.0, "fade_in": 2.0, "fade_out": .06},
        {"label": "bars 60-71 (4 bars cut, same harmonic position): the final blow, the fall, the toss; rings out as the poppy lands",
         "src_from": 103.78, "src_to": 122.64, "at": 88.73, "fade_in": .01, "fade_out": .06, "tail_fade": 2.0},
        {"label": "bars 72-end: the quiet outro from the cut back to the village; the closing hit near 'She is still waiting'",
         "src_from": 124.35, "src_to": 155.0, "at": 121.0, "fade_in": .6, "fade_out": .5, "tail_fade": 3.0},
    ],
}

D["_buses_doc"] = "Music sits under the film; dips 3 dB under the strike montage so the clangs read; the vault plays dry (no music)."
D["buses"] = {"music": {"gain_db": -2.0, "auto": [[0, 0], [60.5, 0], [61.3, -4], [88.0, -4], [91.0, 0]]},
              "amb": {"gain_db": 0.0}, "sfx": {"gain_db": 0.0}}
D["master"] = {"lufs": -14, "ceiling": 0.77, "no_glue": True}

Path("audio/sounddesign.json").write_text(json.dumps(D, indent=1))
print("rules", len(R), "samples", len(S), "slices", len(SL))
