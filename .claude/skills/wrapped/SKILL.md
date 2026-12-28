---
name: wrapped
description: Make a short cinematic "Wrapped" film with music about anyone's or anything's year, in a style invented for that subject. Works for a repo, product or project, a person's year with Claude, ChatGPT or Claude Code, anything with dates, such as workouts or reading, or any topic in the world, such as brown bears, an election or a war. Covers this year by default, or any time range. Use when the user asks for a wrapped, year in review or recap film, or wants to change one.
user-invocable: true
argument-hint: "[what it's about] [time range] [quick | standard | full] | [what to change]"
---

# Wrapped

Make a short film, about a minute, that someone would send to a friend. You're the director: the picture, the pacing, the type and the music are yours to invent.

## What great looks like

- **It could only be about this subject.** Swap the title for another and it should stop making sense.
- **It has one visual idea** that grows from the first shot to the last, not a series of slides.
- **The words are about the subject, never the style.** No caption introduces, explains or justifies the picture. If it needs that, find a better picture. The one exception is a few words on what a mark counts, when people need it to read a number.
- **It makes one point.** You can say it in a sentence before you draw anything, and every scene builds to it. A list of highlights isn't a point, however good it looks. A viewer comes away with that, and one thing they didn't know.
- **A stranger gets it.** Someone who has never heard of the subject can say afterwards what it is and what happened.
- **It looks and sounds finished.** Any frame could be a poster. The music belongs to it.

## What must hold

1. **Every word and number is true**, checked at its source. Round so it stays true ("27,000+" only if it's more). If a picture stands for a number, it's the right number.
2. **Nothing private or confidential gets out.** Read [sharing](references/sharing.md) before writing captions.
3. **It's fair**, and gentle where people were hurt.
4. **The user sees the captions and stills before the full render.** For a person or a topic, wait for their OK. If nobody is there to answer, finish it, keep it private and say it still needs their OK.
5. **Made-up data says so,** on the first shot and the last.

Everything else here is advice.

## How it usually goes

`S` is this skill's folder. `W` is a work folder **outside any repo**, because it holds private stats and many frames. You need Node, Playwright with Chromium, ffmpeg, and Python 3 with numpy.

1. **Settle the subject and dates.** Use what they said. In a repo with nothing else said, it's that project. No dates means this calendar year. If a topic is broad, ask what angle they want, or pick one and say so if they can't answer. Offer the three speeds below in the same message. If they've already said, or don't answer, don't wait: use Standard and say so.
2. **Find the story.** Gather more than you need, then work out two or three different points the subject could make, each with its ending, and keep the strongest. It takes a minute or two and matters more than anything after it. Mention the others when you show the captions. Then ask what shape the subject already has. If something happened, with a turn and an ending, tell it as a story. If it's made of parts people know by name, a tour of those parts may be clearer. Many are a bit of both. Leave out big news that doesn't serve the point, unless that would mislead, and tell the user what you left out. [Facts](references/facts.md) covers git history, chat exports, dated lists, metrics and web research.
3. **Find the look.** Study the subject first: a project has a brand, an animal has a habitat, an event has places. Think of a few different ideas, then pick the one that fits only this. [Look](references/look.md) has ways in, and notes on craft.
4. **Write the captions.** Read [clarity](references/clarity.md) first. Title the film after its subject, not the tool that made it. A minute holds about ten captions, title included, and one with two sentences counts as two. Run up to 90 seconds rather than rush them.
5. **Make it.** `node $S/scripts/film.cjs setup $W`, then write `$W/story.json` and `$W/scene.js`, plus `$W/score.py` for music. [Tool](references/tool.md) explains the parts. [Graphics](references/graphics.md) helps you choose between Three.js, canvas, shaders and others. Draw stills early and often: `film.cjs stills $W`, then look at `$W/sheet.jpg`. Then `film.cjs preview $W` shows the motion.
6. **Check it.** `python3 $S/scripts/check.py $W/story.json`, inside the project if there is one. It catches slips, not meaning, so reread every caption as a stranger would, and list anything you worked out yourself rather than read.
7. **Show it to fresh eyes.** You know what everything means, so you can't judge whether it's clear. Do the [cold viewing](references/clarity.md) on the preview and fix what it finds. Look at one full-size frame per scene too, and settle every word now: fixing them after the full render means doing it twice. Then show the user the captions and stills.
8. **Finish.** `film.cjs render $W`, `film.cjs encode $W`, then look through the finished film. Ask the user to listen before they share it, since you can't. Send `film.mp4`. If you can publish pages, publish `$W/page/` privately and let the user decide who sees it. If `$W` is temporary, offer to keep the story, scene and score somewhere lasting.

## Speed or quality

| | Look | Fresh viewers | Roughly |
|---|---|---|---|
| **Quick** | One simple picture that's fast to draw, usually flat 2D. 30 to 60 seconds, two to five things | One | 10 minutes |
| **Standard** (default) | Whatever suits the subject, kept light to draw | One, and a second if the first misread the story | 20 minutes |
| **Full** | As rich as the idea deserves, detailed 3D included | Two to four | 20 to 40 minutes |

Whatever the speed, the story comes first. Richer pictures on a weaker story lose to a simple film with something to say.

Times are for a 4-core machine with no GPU. Facts, privacy and fairness get the same care at every speed. "Make it quick" or "go all out" is an answer, so don't ask again.

**Overlap what doesn't depend on each other.** Write the music while the scene is being drawn, and look up several facts at once. Only the full render needs the machine to itself.

## Changing a film

Change the smallest thing that does it, show stills, then redo only the seconds that changed (`render $W 12-18`) and update the same page. If the last shot looks back over the film, redo that too. For a project, keep its story, scene and score in the repo, e.g. `docs/wrapped/2026/`, so it can be changed later. Never put a personal film in a repo unless the user asks.

Keep one subject's private numbers, brand files and stories out of this folder, so it can be copied to anyone as is.
