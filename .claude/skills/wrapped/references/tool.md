# The film tool

`film.cjs` turns pictures into a film. It doesn't care how they're made.

| File in `$W` | What it is |
|---|---|
| `scene.js` | Draws the film. `window.frame(t)` returns second `t` as base64 JPEG, and `window.ready = 1` says it has loaded. [Graphics](graphics.md) covers how to draw it. |
| `story.json` | The words and facts. The scene reads it. |
| `score.py` | Optional. `score.py out.wav <tone>` writes the music. Or put a `score.wav` there that the user has the rights to. |
| `scene/`, `brand/` | Pictures, fonts and models the scene loads. Nothing else in `$W` is served except npm packages. |
| `validate.cjs` | Optional. Returns a list of problems with the story, for a scene with fixed limits. |

## story.json

| Field | Meaning |
|---|---|
| `title`, `period` | Needed. `title` is the film's name, "World Cup Wrapped", and also names its page. `period` is what viewers read. Keep it plain: "2026" if everything shown, totals included, is from 2026, even when the 12 months started a day or two earlier. For numbers that cover exactly the 12 months up to today, use "The past 12 months". Otherwise use months, such as "Jun 2025 to May 2026". |
| `dates` | The exact dates, such as "December 31, 2025 to December 30, 2026", shown under the player on the film's page. Needed with "The past 12 months", which means nothing a year later. |
| `cards` | Every caption, in order: `lines`, and optional `sub`, `stat` and `sources`. This is what gets checked, read to people who can't see the film, and listed as sources, so any words on screen belong here. Add whatever else your scene needs. |
| `stat` | `value` and `label` as shown, plus `actual` and `source`, which never are. |
| `facts` | For a number inside a line, in digits or in words ("one of eight", "billions"): a list of `value`, `actual`, `source`, such as `{"value": "over $640 million", "actual": 641059523, "source": "https://..."}`. |
| `names` | Titles with digits in them, such as `["Toy Story 5"]`, so the check doesn't take them for figures. |
| `description` | One sentence on what the film shows, for people who can't see it. |
| `seconds`, `size`, `fps` | Default 60, `[1920, 1080]`, 24. Vertical is `[1080, 1920]`. |
| `style` | For the player page: `ground`, `ink`, `accent`, `buttonInk` as `#rrggbb`, and `font` as `brand/<file>.woff2`. |
| `tone` | `bright` or `quiet`. |
| `personal`, `anonymous`, `topic` | Turns on stricter checks. Use `topic` and `personal` together for a real person's public work. |
| `asOf`, `sources`, `primary`, `claim` | Topics: the date you checked, a list of links for each card (`"sources": ["https://..."]`), `"primary": true` if a link is where the number comes from, and `"claim": false` for a card that states no fact. |
| `images` | Links to where real pictures and clips came from. A topic's page lists them. |
| `poster` | Second to use as the thumbnail. |

Words your scene draws from anywhere else, such as labels on an axis, aren't checked. Check those yourself. `credit` is optional small print for the last shot; make sure it can be read.

## Commands

- `film.cjs setup $W [npm packages]` makes the folder and never overwrites your files. Fonts are easiest this way: `setup $W @fontsource/fraunces` also copies the files and licence into `brand/`.
- `film.cjs clip $W dog.mp4 [3-8]` turns a video, or those seconds of it, into frames the scene can draw. Do it after setting `fps` and `size`.
- `film.cjs stills $W [seconds ...]` draws moments at half size into `$W/sheet.jpg`. It takes seconds, so use it constantly.
- `film.cjs preview $W [12-18]` draws the film small at 12 frames a second into `preview.mp4`, with the music if there is any, with a sheet of its motion in `motion.jpg`, and says how long the full render should take. Name a short range around fast moments to see every other frame. Do this before the full render: it shows what stills miss, like captions sliding off, pops and empty seconds.
- `film.cjs render $W` draws every frame. Run it in the background. It resumes if interrupted, but starts over if the film changed.
- `film.cjs render $W 12-18` draws only those seconds. **After a small fix, always do this** instead of starting over.
- `film.cjs encode $W` adds the music and writes `$W/page/`: `film.mp4` under 30 MB, `poster.jpg`, `index.html` and any font. It takes one to three minutes.

Extra data for the scene, such as a list of runs, goes in `$W/scene/`.

## Photos and clips

Put photos in `$W/scene/`. JPEG, PNG, WebP and AVIF load as they are, the right way up. Convert iPhone HEIC photos to JPEG first. `<video>` doesn't work here, so run `clip` on each video: it writes numbered frames to `scene/clips/<name>/`, and its sound beside them as `<name>.wav` for `score.py` to mix in.

```js
const pic=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(Error('missing '+src));i.src=src});
const beach=await pic('scene/beach.jpg'); // photos: load once, before ready
// a clip of `count` frames that starts at second `start`: load each frame inside frame(t)
const clip=(name,start,count,t)=>pic(`scene/clips/${name}/${String(Math.min(count-1,Math.max(0,Math.round((t-start)*FPS)))).padStart(5,'0')}.jpg`);
X.drawImage(await clip('dog',12,96,t),x,y,w,h);
// fill a box without stretching. fx, fy: the point to keep in view, 0 to 1. zoom: 1 and up, move it slowly with t
const cover=(i,x,y,w,h,fx=.5,fy=.5,zoom=1)=>{const k=Math.max(w/i.width,h/i.height)*zoom,sw=w/k,sh=h/k,at=(f,all,part)=>Math.min(all-part,Math.max(0,f*all-part/2));X.drawImage(i,at(fx,i.width,sw),at(fy,i.height,sh),sw,sh,x,y,w,h)};
cover(beach,0,0,W,H,.3,.4,1+.05*(t-12)/4);
```

Choose the point to keep in view for each picture, by looking at it.

In Three.js, draw them on a canvas and use that as the texture. Shrink a large photo onto a canvas once and reuse it, rather than scaling it on every frame.
