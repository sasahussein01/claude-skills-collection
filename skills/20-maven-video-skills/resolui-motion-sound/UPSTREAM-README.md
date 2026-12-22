<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Soft, frame-synced sound design for any silent video — as an AI skill.

**English** · [العربية](docs/i18n/ar/README.md) · [Español](docs/i18n/es/README.md) · [Français](docs/i18n/fr/README.md) · [Deutsch](docs/i18n/de/README.md) · [Português (BR)](docs/i18n/pt-BR/README.md) · [Русский](docs/i18n/ru/README.md) · [简体中文](docs/i18n/zh-CN/README.md) · [日本語](docs/i18n/ja/README.md) · [한국어](docs/i18n/ko/README.md) · [Türkçe](docs/i18n/tr/README.md) · [हिन्दी](docs/i18n/hi/README.md) · [Bahasa Indonesia](docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** teaches an AI to do what a sound designer does: understand a brand from its frames, ask what the sound should *feel* like, write a frame-accurate event sheet, synthesize every sound from scratch (no samples, no licensing), measure the result and deliver the video with sound.

- 🎬 **Reads the picture** — motion peaks, scenes and identity from any silent UI / product / motion video.
- 🗣️ **Asks for a feeling, not a spec** — “like turning a new, perfect gear” is enough.
- 🎹 **Synthesizes everything** — soft detents, glass bells, air whooshes, warm depth; one key, overlapping tails.
- 📏 **Measures before it delivers** — LUFS, true-peak, spectrum and sync offsets, verified.

## 🎧 Hear the difference

<table>
<tr>
<td align="center" width="50%">
<a href="examples/clyro/source_silent.mp4"><img src="assets/media/poster-before.png" alt="Before — silent source"></a><br>
<b>Before — silent source</b><br>
<a href="examples/clyro/source_silent.mp4">▶ Watch the silent source</a>
</td>
<td align="center" width="50%">
<a href="examples/clyro/result_v2_with_sound.mp4"><img src="assets/media/poster-after.png" alt="After — Resolui v2"></a><br>
<b>After — Resolui v2</b><br>
<a href="examples/clyro/result_v2_with_sound.mp4">▶ Watch with sound</a>
</td>
</tr>
</table>

Same video stream, new audio: −16.5 LUFS, one key (D-major pentatonic), 110 sound events. Full sound map: [`sound_map.md`](examples/clyro/sound_map.md)

## 🧭 How it works

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Interview → analyze → event sheet → render → master → verify. Details: [Architecture](docs/project/architecture.md)

## 🚀 Quick start

Requires Python 3.9+ and `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Getting started](docs/start/getting-started.md)

## 🧩 Use it as an AI skill

The `resolui/` folder is a self-contained skill. Its entry point tells the AI exactly how to interview the user, analyze any video, choose a palette and deliver: [`resolui/SKILL.md`](resolui/SKILL.md)

```bash
# Claude Code (project: .claude/skills)
cp -r resolui ~/.claude/skills/resolui-motion-sound
# create the parent folder first: mkdir -p <skills folder>
# Codex (project: .agents/skills)
cp -r resolui ~/.agents/skills/resolui-motion-sound
# Antigravity (project: .agents/skills)
cp -r resolui ~/.gemini/config/skills/resolui-motion-sound
# Cursor
cp -r resolui ~/.cursor/skills/resolui-motion-sound
# Other agents / claude.ai: zip the `resolui/` folder (or point the agent at resolui/SKILL.md)
```

> *“Add soft, premium sound to this video — like turning a new, perfect gear.”*

## 🎛️ Identity palettes

| Palette | Feel |
|---|---|
| `soft_gear` | Soft, rounded, “a perfect new gear”: wooden detents, glass bells, warm low layer (default) |
| `glass_minimal` | Airy, clean, Apple-like: more glass, long gentle tail |
| `playful_pop` | Bouncy and friendly: higher, brighter, short crisp tail |
| `premium_dark` | Low, warm, cinematic: restrained, long tail, strong depth |
| `mechanical_tech` | Tight, tactile, dry room: dev tools, hardware, automation |

## 🗂️ Repository map

```text
Resol-ui-motion-sound-skill/
├── resolui/                  # ← the skill (install this folder)
│   ├── SKILL.md              #   AI operating manual (entry point)
│   ├── references/           #   interview bank · identity recipes · event catalog · craft · sources
│   ├── palettes/             #   soft_gear · glass_minimal · playful_pop · premium_dark · mechanical_tech
│   ├── scripts/              #   analyze_video · draft_events · render · master_mux · verify · soundkit/
│   └── requirements.txt
├── examples/clyro/           # silent source · result v2 · events.json · sound_map · original scripts
├── docs/                     # start/ · guides/ · project/ · i18n/<lang>/
├── assets/                   # brand logos (light/dark, SVG + PNG) · media posters
├── tests/                    # smoke tests (CI)
├── tools/                    # brand-asset and README generators
└── .github/                  # CI, issue and PR templates
```

## 📚 Documentation

| | |
|---|---|
| 🤖 [AI operating manual](resolui/SKILL.md) | 🚀 [Getting started](docs/start/getting-started.md) |
| 🎤 [Interview question bank](resolui/references/interview-question-bank.md) | 🏗️ [Architecture](docs/project/architecture.md) |
| 🎨 [Identity recipes](resolui/references/identity-recipes.md) | 📖 [How the example was made](docs/guides/how-we-built-it.md) |
| 🧾 [Event catalog](resolui/references/event-catalog.md) | 🖼️ [Brand guidelines](docs/project/brand.md) |
| 🎓 [Sound-design theory guide (Arabic)](docs/guides/sound-design-guide-ar.md) | |

## 🛠️ How the example was made (summary)

1. Started from a long sound-design guide and one metaphor: “like turning a new, perfect gear — soft and light.”
2. Read the video frame by frame (motion peaks, zoom montages) before choosing a single sound.
3. Rendered, measured, found the reverb louder than the dry sound, fixed it — then added a low *depth layer* after one line of feedback.
4. Turned the one-off script into an event-sheet engine + palettes + an interview, so any video can follow the same path.

**[Read the full story →](docs/guides/how-we-built-it.md)**

## 🎨 Brand

Resolui's mark is *Re · Sol · Do*: two hollow notes waiting, one solid note that has settled. Logos adapt to light and dark themes. [Brand guidelines](docs/project/brand.md)

![brand sheet](assets/brand/brand-sheet.png)

## 🤝 Contributing

New palettes, event recipes, translations and bug reports are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

MIT © Resolui contributors. Logo text uses Google Sans (SIL OFL), outlined.

<div align="center">

<sub>Made with care for people who want video to sound as good as it looks.</sub>

</div>
