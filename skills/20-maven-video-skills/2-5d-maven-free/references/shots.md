# Shot guide

## Cast and locations

| ID | Silhouette and costume | Example location |
|---|---|---|
| lina | Copper bun, teal scrubs and badge | clinic |
| omar | Curls and a pine-green apron | cafe |
| sara | High bun, glasses, coral shirt | classroom |
| noura | Silver bob, pearls and violet shirt | home |
| karim | Beard, navy shirt and tie | office |
| zayd | Teal cap, yellow shirt and backpack | park |

Every actor works on every set. The clothing stays with the actor. Edit scripts/cast.py for custom colors, props or silhouettes. Set geometry and palette live in scripts/sets.py. scripts/acting.py holds two-link hand targets and facial controls. Rebuild from JSON after changing these files.

## Story format

Use UTF-8 JSON. Follow assets/story.json for two actors and Arabic captions, or assets/demo.json for all six locations. The default is 60 fps. 24 and 30 are also supported. Each shot has a set, seconds, camera and one to three actors. Each duration rounds to the nearest frame. Use a minimum of two frames.

- Camera choices are wide, push, pull, slide, high and close. Use wide for a gesture and close for a reaction. With two or three people the camera backs up to fit them. For a tighter reaction, cut to a single actor.
- Each actor needs a unique id within the shot and an action. Choose idle, wave, present, think, point, walk, nod or surprise. Optional mood values are happy, curious, neutral and worried. The walk moves toward the camera over 1.14 metres. Its speed depends on the shot length. Start with 1.3 seconds.
- Actor x and y are optional metre offsets. X increases to screen right, Y toward the back wall. The camera looks along positive Y. The actor faces the camera at turn 0. Positive turn rotates toward screen right. Defaults space the cast automatically. For exchanges start with turns of 25 and -25 degrees. When one person waves or points toward the other, try x values of -0.46 and 0.46 and check for hand overlap. A wide gesture is easier to read on the outside of the pair.
- Optional shot fields from and to override the camera with smooth interpolation. Supply both as seven numbers [camera X, Y, Z, target X, Y, Z, focal length in mm]. Keep the camera field. Try `"from":[-0.3,-3,1.5,0,0,1,38],"to":[0.15,-1.6,1.5,0,0,1.39,40]` for one person.
- Captions are optional top-level arrays of [start, end, text] in absolute seconds. Add a fourth value "label" for a red callout. Keep one phrase per line, around two to five words. Keep times within the sum of rounded shots. Use plain text without braces or backslashes. An example is `"captions":[[0,0.8,"The door opened"],[0.15,0.75,"OPEN","label"]]`. Voice text sits at 72% height. Shorten overflowing lines or change the font size in finish.py. No automatic speech transcription is included.

## Production workflow

Find the spoken beats first. Put a visible action on the opening beat. Follow a wide setup with a closer reaction, then show the result. Hard cuts, a short hold after a reveal, and restrained movement work well. Match the intended character and place across shots. A gesture needs space on both sides of the face. Avoid cutting while an object changes hands unless the two poses line up.

Run proof, then inspect one midpoint per shot. Render a short test with --scale 25 or 50 for motion. These create lower-resolution source frames. Finish always outputs 1080 × 1920, so use the default 100 for the final. Use separate output folders for tests and final. The scripts refuse existing frame directories and movies. Do not reuse interrupted renders.

The blend file has a collection per set and per actor. The first frame is 1. Change poses on the parented pivots. Constant interpolation keeps cuts sharp. Actors outside the current shot are parked behind the camera. For hand edits, first make a complete frames run to generate frames/story.json. Duplicate the output folder, then render the edited .blend into that copy's frames directory as six-digit JPEGs from 000001.jpg. Set the Blender output prefix to the absolute frames path followed by /######. Preserve frame count and frame rate. Run finish.py on the copy. Captions and audio are added only at export.

## Checks

Watch the first and last seconds, every camera move and the transitions. Check Arabic joining, punctuation, clipped lettering, eye direction and contact with furniture. The optional audio input should be a finished recording or premix. The exporter targets −15 LUFS and −2 dBTP and pads short recordings. It rejects longer tracks so narration is preserved. Verify the actual encoded output. For example, run

```sh
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames,duration -of compact build/film.mp4
ffmpeg -hide_banner -i build/film.mp4 -vf blackdetect=d=0.016:pix_th=0.05 -an -f null -
ffmpeg -hide_banner -i build/film.mp4 -af ebur128=peak=true -vn -f null -
```

The last command applies to films with audio. Listen for clipped syllables and distracting sound effects. The package does not contain voices, music, fonts or third-party reference footage.


