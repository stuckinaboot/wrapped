# Choosing how to draw it

Pick the look first, then the simplest tool that can do it well. 3D isn't automatically more cinematic: a flat style with good light and movement beats a plain 3D one.

| Tool | Good for | Time for a 60 s film |
|---|---|---|
| **2D canvas** | Paper, ink, print, maps, silhouettes, type, thousands of small things | About 1 minute |
| **SVG**, drawn onto a canvas | Clean shapes, logos, rough or torn edges with filters | About 1 minute |
| **Shader** (WebGL) | Sky, water, smoke, light, texture, anything abstract | 3 to 12 minutes |
| **Three.js** | Real depth, camera moves, places, many objects in one light | 4 to 10 minutes, more with rich light |
| **Anything else** | Blender, Python, ffmpeg or whatever is installed | Depends |

Times are from a 4-core machine with no GPU. Mixing works well: a shader sky behind canvas shapes, or canvas type over a 3D scene.

## Setting up

- **Three.js** 0.170 is installed: `import * as THREE from 'three'`, with extras from `three/addons/`. If you're unsure of an API, check the docs for that version or the installed copy, since it changes between versions.
- **Other libraries:** `npm i` them in `$W`, then import the file by path: `./node_modules/<package>/<file>.js`. They must not load anything from the web.
- **No browser at all:** write 1920x1080 frames to `$W/frames/00000.jpg` onwards, and run only `encode`. The story file is still needed for the page and the checks.

## What goes wrong

- **Different every time.** Work out everything from `t`. Frames are drawn out of order by several browsers, so nothing can depend on the frame before. Replace `Math.random`, clocks, CSS animation and step-by-step physics with seeded noise and formulas, or compute the whole simulation before setting `ready`.
- **Black or empty frames.** Give WebGL `preserveDrawingBuffer: true`, and wait for every font, image and model before setting `ready`.
- **Too slow.** There's no GPU. `preview` tells you what the full render will cost. Draw things that don't move once and reuse them, use instancing for repeated objects, and lower shadow and sample counts before dropping ideas. In shaders, skip the work for hidden pixels and use less smoothing up close.
- **Looks like a demo.** Default materials, a black background and even light give 3D away. Set one strong key light and a softer opposite colour, add haze so far things fade, give the sky a gradient, and finish with tone mapping, a little bloom and grain.
- **Flicker.** Thin lines and tiny distant detail shimmer in motion. Draw larger and shrink, or thicken and fade them.
- **Text.** Draw captions on a 2D canvas, either over the picture or as a texture on something in it: painted on grass, printed on a shoe. The second looks better, but hold the camera still while people read.

## Pictures and models

Drawing it in code keeps it original and free of rights questions. If you use an image, font, model or music file, check that its licence allows sharing and note where it came from. If you can generate images, keep one style throughout, and never pass off a generated picture as a photo of a real event.
