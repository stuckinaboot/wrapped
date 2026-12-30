# Finding a look

## From a project

A project's film should look like the project. Before having ideas, answer these from the live site and its code:

| Question | Where to look |
|---|---|
| What do people come here to do? | Home page, main menu, README |
| Is there a mascot, character or avatar style? | Public images, empty and error pages, social images |
| Which object or shape would a user recognise? | Cards, badges, logo parts, icons, maps |
| How does it look and move? | Colours, fonts, borders, animations, dark or light |
| How does it talk? | Tagline, button labels, repeated phrases |
| What changed for users this year? | Commit titles, then the page itself |

Look at the images; file names mislead. Then sort the list into **use** and **skip**, each with a reason:

- **Use** what users would recognise straight away, that is live now, and that helps tell a chapter.
- **Skip** stock art, old or hidden features, private data, and anything made by someone else, including user uploads and partner characters, unless the user says it's fine.
- **Don't force it.** An image in the repo may not be used anywhere. Search the code for where it appears, and skip it if users don't see it. One or two picks is plenty, and none is fine.

If an object is part of the UI, redraw it with made-up content. Never use a real user's card, name or picture. Fonts, logos and pictures go in `$W/brand/`.

## From anything else

Ask what the subject looks, sounds and moves like, then find one picture that can hold the whole story and change as it goes. The best ones come from an object or place the subject already has, not from a general symbol for time or growth.

Ask of each idea: can it show a ranking, a peak and an oddity, or only more of one thing? What happens in the middle, when things go wrong or quiet? What does the last shot show that the first couldn't?

Don't use company logos or make the film look like it came from them, unless it's the user's own project.

## Craft

What tends to separate a film from a slideshow:

- **Something always moves**, with weight: ease in and out, overlap, let things settle. Camera, light and weather count.
- **Watch the middle.** That's where films turn into slides: a title and a figure, one after another. Let the picture do the telling there, and cut any scene that says nothing new. Let facts arrive in different ways: a ranking that overtakes itself, a guess before the answer, a total that builds, a close-up on one odd thing.
- **Contrast.** Wide and close, busy and still, loud and quiet. Hold the best image longer than feels safe. If every fact gets the same size, time and sound, none of them lands, so give the two or three biggest far more of all three. On a serious subject, that weight comes from space and silence, not spectacle.
- **Depth and light** even in flat styles: layers, haze, shadows, grain, a light source that changes.
- **Type is part of the picture.** A typeface that suits the subject, few words, time to read them, clear of anything that moves behind them. Keep each caption fully in view and still enough to read for about 2.5 seconds, longer if it has a number.
- **Numbers become pictures.** 81 bears on a hill beat "81".
- **If each mark is one thing, prove it.** Count them in code, and check that none hide or merge.
- **Check what's easy to miss.** Something hidden is really hidden until its reveal, light and effects don't cross the words, and plants, animals, buildings and weather belong to the real place.
- **Music follows the cuts**, builds, and lands its ending.
- **A last image worth pausing on.** It will be the thumbnail.

Then look at your stills as a stranger would: what's the weakest frame? Fix that one, and look again.

## Music

- Take the tempo from the subject if it has one: footsteps, a heartbeat, a machine. Choose it so that bars fit the length, and put cuts and big moments on the beat.
- Give it a shape: a quiet start, something held back in the middle, a full moment, then a real ending. Silence is a tool.
- Small sounds tied to the picture do a lot: a stitch, a kick, a page.
- `score.py` can build it with numpy: plucked strings, soft pads, bells, noise for wind or crowds, a little echo.
- You can't hear it, so check what you can: loudness of about -18 to -14 LUFS in the finished film, which `encode` makes 3 dB quieter than your score (`ffmpeg -i film.mp4 -af ebur128 -f null -`), no clipping, hits landing where the picture does.
