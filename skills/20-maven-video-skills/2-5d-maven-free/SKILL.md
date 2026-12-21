---
name: 2-5d-maven-free
description: "2.5D Maven FREE creates short vertical cel-shaded stories and explainers in Blender. Use for Maven 2.5D reels, multi-shot cartoon scenes, animated characters, and narrated Arabic or English Shorts with timed captions. Includes six interchangeable actors and six locations."
---

# 2.5D Maven FREE

For installation and a sample request in Iraqi Arabic see [دليل البداية](references/start-ar.md). To install in Codex, extract the entire 2-5d-maven-free folder into ~/.codex/skills/ and open a new chat.

Start from [the cast and location sheet](assets/catalog.jpg). For an editable example open [Maven.blend](assets/Maven.blend) in Blender 5.2, switch to camera view and rendered shading, and scrub the six markers. The nine-second demo is silent. Its source is [demo.json](assets/demo.json).

## Make a short

1. Identify the hook, the change and the outcome. Match cuts to the actual spoken words. Use supplied narration or make a silent animatic. Keep Arabic narration user-recorded. When no recording is available, label the timing provisional.
2. Copy [story.json](assets/story.json) into a new project. Replace the example with the requested story. Choose IDs and fields from [the shot guide](references/shots.md). A project can use any actor on any set. Keep the same actor ID across cuts.
3. Run the following commands from the skill directory, replacing paths as needed. Use a new output directory for each revision. Blender runs in a separate clean background process. Do not run studio.py in an open working scene as it resets the scene.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/studio.py -- assets/story.json build --mode proof --scale 50
blender -b --factory-startup --python-exit-code 1 --python scripts/studio.py -- assets/story.json build --mode blend
blender -b --factory-startup --python-exit-code 1 --python scripts/studio.py -- assets/story.json build --mode frames
python scripts/finish.py build --font Arial
```

4. Inspect the numbered proof images before committing to full frames. Check faces, limbs, hand contact, horizontal margins, and caption space. The optional blend command bakes editable pivots, a camera and markers into build/Maven.blend. The frames command regenerates from JSON. For hand-edited Blender projects see the shot guide.
5. Add `--audio narration.wav` to the last command for a recorded track. Add `--ink` for the extra contour pass used in the catalog. The final is build/film.mp4. Check the first and last frames, every cut, captions, and the complete audio before delivery. Report silent drafts and any unverified audio.

## Requirements

Blender 5.2 with EEVEE builds the scenes without add-ons. Export needs Python 3.10+, FFmpeg with libx264 and FFprobe. Burned captions need FFmpeg with libass and a locally installed font. Use an Arabic-capable family for Arabic. Only the optional ink pass requires opencv-python. On Windows substitute the installed blender.exe path and use py -3.12 for Python. See [the workflow](references/shots.md) for setup, variations and checks.


