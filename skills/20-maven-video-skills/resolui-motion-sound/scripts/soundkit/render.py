"""Event-sheet renderer: project JSON + palette JSON -> stereo float mix (raw, un-mastered)."""
import json, os
import numpy as np
import scipy.signal as sg
import scipy.io.wavfile as wf
from scipy.signal import fftconvolve

from . import voices as V
from .notes import hz

SR = V.SR
TAIL = 3.0

DEFAULT_PALETTE = {
    "name": "soft_gear",
    "transpose": 0,
    "main_gain_db": 0.0,
    "depth_gain_db": 0.0,
    "depth_enabled": True,
    "reverb": {"long_rt": 2.0, "long_wet": 1.0, "short_rt": 0.28, "short_wet": 0.75},
    "pad_db": -23.0,
    "pad_lowpass": 1500,
    "voice": {"wood": 0.6, "bright": 1.0, "bell_detune": 0.0025},
    "master": {"hp": 55, "lp": 14500, "lufs": -16.5, "limit": 0.84},
}


def load_palette(name_or_path, palettes_dir=None):
    p = json.loads(json.dumps(DEFAULT_PALETTE))
    if name_or_path:
        path = name_or_path
        if not os.path.exists(path):
            base = palettes_dir or os.path.join(os.path.dirname(__file__), "..", "..", "palettes")
            path = os.path.join(base, name_or_path + ".json")
        with open(path, encoding="utf-8") as f:
            user = json.load(f)
        for k, v in user.items():
            if isinstance(v, dict) and isinstance(p.get(k), dict):
                p[k].update(v)
            else:
                p[k] = v
    return p


def _make_ir(rt, pre, seed, ratio=0.5):
    r = np.random.default_rng(seed)
    L = int(SR * (rt * 1.1 + pre)); t = np.arange(L) / SR; tt = np.clip(t - pre, 0, None)
    n = r.standard_normal(L)
    hi = V.lp(n, 9000) * np.exp(-6.9 * tt / (rt * ratio))
    lo = V.lp(n, 2200) * np.exp(-6.9 * tt / rt)
    ir = (hi * 0.6 + lo) * (t >= pre)
    ir *= np.minimum(tt / 0.008, 1)
    return ir / np.sqrt(np.sum(ir ** 2))


def _db(x):
    return 10 ** (x / 20)


def _pan_gains(p):
    a = (np.clip(p, -1, 1) + 1) * np.pi / 4
    return np.cos(a), np.sin(a)


class Mixer:
    def __init__(self, duration, palette, depth=None):
        self.dur = duration
        self.P = palette
        self.NT = int((duration + TAIL) * SR)
        self.dry = np.zeros((self.NT, 2)); self.rvb = np.zeros(self.NT); self.rsm = np.zeros(self.NT)
        self.tr = palette.get("transpose", 0)
        self.depth = palette.get("depth_enabled", True) if depth is None else depth

    # -------- helpers
    def f(self, x):
        return hz(x, self.tr)

    def place(self, sig, t0, gain_db, pan=0.0, rv=0.0, rs=0.0):
        i0 = int(round(t0 * SR))
        if i0 >= self.NT:
            return
        if i0 < 0:
            sig = sig[-i0:]; i0 = 0
        n = min(len(sig), self.NT - i0)
        if n <= 0:
            return
        s = sig[:n] * _db(gain_db)
        if isinstance(pan, (list, tuple)):
            pan = np.linspace(pan[0], pan[1], n)
        if s.ndim == 1:
            gl, gr = _pan_gains(pan if np.ndim(pan) == 0 else np.asarray(pan)[:n])
            L, R, mono = s * gl, s * gr, s
        else:
            gl, gr = _pan_gains(pan if np.ndim(pan) == 0 else 0.0)
            L, R, mono = s[:, 0] * gl * 1.414, s[:, 1] * gr * 1.414, s.mean(axis=1)
        self.dry[i0:i0 + n, 0] += L; self.dry[i0:i0 + n, 1] += R
        if rv: self.rvb[i0:i0 + n] += mono * rv
        if rs: self.rsm[i0:i0 + n] += mono * rs

    def add(self, sig, ev, t=None, db=None, pan=None):
        """Place a voice using the event's common fields (t, db, pan, rv, rs, reverse, layer)."""
        layer = ev.get("layer", "main")
        gain = ev.get("db", -24.0) if db is None else db
        gain += self.P.get("depth_gain_db", 0.0) if layer == "depth" else self.P.get("main_gain_db", 0.0)
        tt = ev["t"] if t is None else t
        if ev.get("reverse"):
            sig = sig[::-1].copy(); tt = tt - len(sig) / SR
        self.place(sig, tt, gain, ev.get("pan", 0.0) if pan is None else pan, ev.get("rv", 0.0), ev.get("rs", 0.0))

    # -------- event dispatch
    def event(self, ev):
        fx = ev["fx"]
        if ev.get("layer") == "depth" and not self.depth:
            return
        v = self.P.get("voice", {})
        wood = ev.get("wood", v.get("wood", 0.6)); bright = ev.get("bright", v.get("bright", 1.0))
        det = ev.get("detune", v.get("bell_detune", 0.0025))
        F = self.f
        rng = V.rng
        if fx == "detent":
            self.add(V.detent(F(ev["note"]), ev.get("vel", 1.0), ev.get("dur", 0.5), wood, bright), ev)
        elif fx == "bell":
            self.add(V.bell(F(ev["note"]), ev.get("dur", 1.6), bright, det), ev)
        elif fx == "chord":
            self.add(V.chord([F(n) for n in ev["notes"]], ev.get("dur", 1.6), ev.get("bright", bright), det), ev)
        elif fx == "plink":
            self.add(V.plink(F(ev["note"]), ev.get("dur", 0.7)), ev)
        elif fx == "pop":
            self.add(V.pop(F(ev["note"]), ev.get("dur", 0.25)), ev)
        elif fx == "keytick":
            self.add(V.keytick(F(ev["note"]), ev.get("vel", 1.0)), ev)
        elif fx == "paper":
            self.add(V.paper(ev.get("dur", 0.22)), ev)
        elif fx == "thump":
            self.add(V.thump(ev.get("f0", 120), ev.get("f1", 52), ev.get("dur", 0.35)), ev)
        elif fx == "tock":
            self.add(V.tock(F(ev["note"]), ev.get("dur", 0.35)), ev)
        elif fx == "bloom":
            self.add(V.bloom(F(ev["note"]), ev.get("dur", 2.6), ev.get("attack", 0.28)), ev)
        elif fx == "whoosh":
            self.add(V.whoosh(ev["dur"], ev["f0"], ev["f1"], ev.get("peak", 0.55), ev.get("q", 0.8)), ev)
        elif fx == "gliss":
            f0 = F(ev["f0"]) if isinstance(ev["f0"], str) else ev["f0"]
            f1 = F(ev["f1"]) if isinstance(ev["f1"], str) else ev["f1"]
            self.add(V.gliss(f0, f1, ev["dur"], ev.get("vib", 5.0), ev.get("vdepth", 0.004), ev.get("peak", 0.8)), ev)
        elif fx == "typed":
            self._typed(ev)
        elif fx == "text_burst":
            self._text_burst(ev)
        elif fx == "ratchet_decel":
            self._ratchet(ev)
        elif fx == "progress":
            self._progress(ev)
        elif fx == "pulses":
            self._pulses(ev)
        else:
            raise ValueError(f"unknown fx: {fx!r}")

    # -------- generators
    def _typed(self, ev):
        times = ev.get("times") or list(np.linspace(ev["t_start"], ev["t_end"], ev["count"]))
        pool = [self.f(n) for n in ev["pool"]]
        p0, p1 = ev.get("pan", [-0.15, 0.15]); db0 = ev.get("db", -25)
        for i, tt in enumerate(times):
            f = float(V.rng.choice(pool)); vel = V.rng.uniform(0.35, 0.6)
            p = p0 + (p1 - p0) * i / max(1, len(times) - 1)
            self.add(V.keytick(f, vel), dict(ev, rv=ev.get("rv", 0.07), rs=0.15), t=float(tt),
                     db=db0 + V.rng.uniform(-1.5, 1.0), pan=p)
        if ev.get("lock_note"):
            lf = self.f(ev["lock_note"]); lt = ev["lock_t"]
            self.add(V.detent(lf, 0.85, 0.5, self.P["voice"].get("wood", .6), self.P["voice"].get("bright", 1.0)),
                     dict(ev, rv=0, rs=0.2), t=lt, db=db0 + 4, pan=0)
            bf = self.f(ev.get("lock_bell_note", ev["lock_note"]))
            self.add(V.bell(bf, 1.5, self.P["voice"].get("bright", 1.0), self.P["voice"].get("bell_detune", .0025)),
                     dict(ev, rv=0.55, rs=0), t=lt + 0.005, db=db0 - 1, pan=0)

    def _text_burst(self, ev):
        txt = ev["text"]; n = len(txt)
        pool = [self.f(x) for x in ev["pool"]]; sp = self.f(ev.get("space_note", "D5"))
        p0, p1 = ev.get("pan", [-0.3, 0.3]); db0 = ev.get("db", -26.5)
        for i, ch in enumerate(txt):
            tt = ev["t_start"] + i * ((ev["t_end"] - ev["t_start"]) / max(1, n - 1)) + V.rng.uniform(-0.004, 0.004)
            space = (ch == ' ')
            f = sp if space else float(V.rng.choice(pool))
            vel = 0.75 if space else V.rng.uniform(0.35, 0.55)
            self.add(V.keytick(f, vel), dict(ev, rv=0.06, rs=0.15), t=tt,
                     db=db0 + (1.5 if space else 0) + V.rng.uniform(-1.2, 1.0), pan=p0 + (p1 - p0) * i / max(1, n - 1))

    def _ratchet(self, ev):
        tt = ev["end_t"]; dt = ev.get("dt0", 0.085); ts = []
        while dt > ev.get("min_dt", 0.011):
            tt -= dt; ts.append(tt); dt *= ev.get("ratio", 0.80)
        ts = sorted(ts); f = self.f(ev["note"])
        for k, t_ in enumerate(ts):
            u = k / len(ts)
            self.add(V.detent(f, ev.get("vel0", .3) + (ev.get("vel1", .65) - ev.get("vel0", .3)) * u, 0.25,
                              self.P["voice"].get("wood", .6), self.P["voice"].get("bright", 1.0)),
                     dict(ev, rv=0, rs=0.15), t=t_, db=ev.get("db0", -29) + (ev.get("db1", -24) - ev.get("db0", -29)) * u, pan=0)

    def _progress(self, ev):
        pts = ev["points"]; pt = [p[0] for p in pts]; pp = [p[1] for p in pts]
        step = ev.get("step", 2.5); voice = ev.get("voice", "detent")
        scale = [self.f(n) for n in ev.get("scale", ["D5"])]
        p0, p1 = ev.get("pan", [-0.4, 0.4]); db0, db1 = ev.get("db0", -28), ev.get("db1", -21)
        for pc in np.arange(step, 100.0001, step):
            tt = float(np.interp(pc, pp, pt)); u = pc / 100
            if voice == "tock":
                f = self.f(ev["base_note"]) * (1 + ev.get("rise", 0.5) * u)
                self.add(V.tock(f, 0.15), dict(ev, rs=0.08, rv=0), t=tt, db=db0 + (db1 - db0) * u, pan=0)
            else:
                idx = min(int(u * (len(scale) - 1) + 0.5), len(scale) - 1)
                vel = ev.get("vel0", .35) + (ev.get("vel1", .8) - ev.get("vel0", .35)) * u
                self.add(V.detent(scale[idx], vel, 0.3, self.P["voice"].get("wood", .6), self.P["voice"].get("bright", 1.0)),
                         dict(ev, rs=0.15, rv=0.1), t=tt, db=db0 + (db1 - db0) * u, pan=p0 + (p1 - p0) * u)

    def _pulses(self, ev):
        times = ev.get("times") or list(np.linspace(ev["t_start"], ev["t_end"], ev["count"]))
        pool = [self.f(n) for n in ev["pool"]]; p0, p1 = ev.get("pan", [0, 0])
        for i, tt in enumerate(times):
            f = float(V.rng.choice(pool)); u = i / max(1, len(times) - 1)
            self.add(V.tock(f, ev.get("dur", 0.15)), dict(ev, rs=ev.get("rs", 0.08)), t=float(tt), pan=p0 + (p1 - p0) * u)

    # -------- pad bed
    def build_pad(self, pad):
        t = np.arange(self.NT) / SR
        def gate(points):
            g = np.interp(t, [p[0] for p in points], [p[1] for p in points])
            return sg.sosfiltfilt(sg.butter(2, 1.2, 'low', fs=SR, output='sos'), g)
        out = np.zeros(self.NT)
        for name, ch in pad["chords"].items():
            layer = np.zeros(self.NT); g = gate(ch["gate"])
            for j, n in enumerate(ch["notes"]):
                f = self.f(n)
                for d, ph in ((-0.0014, 0.0), (0.0014, 1.7)):
                    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.05 + 0.017 * j) * t + ph + j)
                    layer += lfo * (np.sin(2 * np.pi * f * (1 + d) * t + ph) + 0.28 * np.sin(2 * np.pi * 2 * f * (1 + d) * t)
                                    + 0.08 * np.sin(2 * np.pi * 3 * f * (1 + d) * t))
            out += layer * g
        out = V.lp(out, self.P.get("pad_lowpass", 1500))
        lv = [p[0] for p in pad["level"]], [p[1] for p in pad["level"]]
        lvl = sg.sosfiltfilt(sg.butter(2, 1.5, 'low', fs=SR, output='sos'), np.interp(t, *lv))
        return V.norm(out) * lvl

    # -------- final sum
    def finish(self, pad, end_fade=True):
        if pad:
            p = self.build_pad(pad)
            self.dry[:, 0] += p * _db(self.P.get("pad_db", -23)); self.dry[:, 1] += p * _db(self.P.get("pad_db", -23))
            self.rvb += p * _db(self.P.get("pad_db", -23) - 17)
        R = self.P["reverb"]
        irL, irR = _make_ir(R["long_rt"], 0.014, 11), _make_ir(R["long_rt"], 0.019, 12)
        sL, sR = _make_ir(R["short_rt"], 0.004, 21, 0.7), _make_ir(R["short_rt"], 0.006, 22, 0.7)
        wl, ws = R.get("long_wet", 1.0), R.get("short_wet", 0.75)
        wet = np.stack([fftconvolve(self.rvb, irL)[:self.NT] * wl + fftconvolve(self.rsm, sL)[:self.NT] * ws,
                        fftconvolve(self.rvb, irR)[:self.NT] * wl + fftconvolve(self.rsm, sR)[:self.NT] * ws], axis=1)
        mix = self.dry + wet
        M = self.P.get("master", {})
        mix = V.hp(mix, M.get("hp", 55)); mix = V.lp(mix, M.get("lp", 14500))
        mix = mix[:int(self.dur * SR)]
        t = np.arange(len(mix)) / SR
        if not end_fade:
            return mix
        fade = np.clip((self.dur - 0.25 - t) / 0.9, 0, 1)
        return mix * (np.sin(0.5 * np.pi * fade) ** 2)[:, None]


def render_project(project, palette, depth=None):
    meta = project["meta"]
    V.seed(meta.get("seed", 2026))
    m = Mixer(meta["duration"], palette, depth)
    for ev in project["events"]:
        if ev.get("skip"):
            continue
        m.event(ev)
    return m.finish(project.get("pad"), meta.get("end_fade", True))


def write_wav(path, mix):
    wf.write(path, SR, mix.astype(np.float32))
