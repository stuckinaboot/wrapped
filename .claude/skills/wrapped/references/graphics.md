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

## Pictures, photos and video

Each scene can use real photos and clips, ones you make up, or a mix: pick whatever serves it best. If the user says which they want, do that.

- **Real ones hit hardest when the subject is theirs,** like their own dog, or when people would know it on sight, like a film's poster. Made-up ones can show what nobody photographed.
- **Build them into the film's world.** A photo pinned to a wall or a clip on a cinema screen belongs. A row of full-screen photos is a slideshow. Match the light, grain and colour around them. One drawn scene among real ones looks like a gap, so mix on purpose.
- **Leave room for the words.** Captions mustn't cover faces. Put the subject on one side and the words on the other, and let the best pictures play a moment without any.
- **Real means real.** Check at the source that each shows the right person, place and date, and that nothing in the background gives away what comes later. Galleries that anyone can add to, such as fan sites, mix in fan art and wrong pictures: match each one against an official page or trailer, and drop it if you can't tell. Don't alter what real people look like or do. Never let a made-up or generated picture pass for a real photo or footage: draw it so nobody could mistake it, or say so on screen.
- **Finding them:** take them from openly published pages, such as an archive, a press page or a trailer, at the largest size. List where each came from in `images` in `story.json`. If others own any, tell the user once, when you hand over the film, that a post using them could be taken down. Whether to use them is the user's choice. If a site blocks you or asks whether you're human, don't try to get round it: tell the user early, and ask them for the files.
- **No pictures? Draw it.** Keep what you don't know plain, and tell the user which details you invented.
- **Fonts, models and music** need a licence that allows sharing.

[Tool](tool.md#photos-and-clips) shows how to load them.
