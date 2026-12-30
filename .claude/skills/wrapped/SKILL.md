---
name: wrapped
description: Make a short cinematic "Wrapped" film with music about anyone's or anything's year, in a style invented for that subject. Works for a repo, product or project, a person's year with Claude, ChatGPT or Claude Code, something of your own, such as your dog's year, anything with dates, or any topic in the world, such as the World Cup, movies or the Epstein files. Covers the past year by default, or any time range. Use when the user asks for a wrapped, year in review or recap film, or wants to change one.
user-invocable: true
argument-hint: "[what it's about] [time range] [quick | standard | full] | [what to change]"
---

# Wrapped

Make a short film, about a minute, that looks back over a stretch of time and that someone would send to a friend. You're the director: the picture, the pacing, the type and the music are yours to invent.

## If you're reading this on the web

Skip this if the skill's other files are next to this one. Otherwise download the whole folder first, because you need its scripts too. Then work from the copy, starting with its `SKILL.md`, which may be newer than this page:

```sh
S=$(mktemp -d) && curl -fsSL https://github.com/stuckinaboot/wrapped/archive/refs/heads/main.tar.gz | tar -xz -C "$S" --strip-components=4 wrapped-main/.claude/skills/wrapped && echo "$S"
```

If that's blocked, `git clone --depth 1 https://github.com/stuckinaboot/wrapped` has it in `.claude/skills/wrapped`. To only read the references, here they are as plain text: [facts](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/facts.md), [sharing](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/sharing.md), [look](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/look.md), [clarity](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/clarity.md), [graphics](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/graphics.md), [tool](https://raw.githubusercontent.com/stuckinaboot/wrapped/main/.claude/skills/wrapped/references/tool.md).

## What great looks like

- **It could only be about this subject.** Swap the title for another and it should stop making sense.
- **It has one visual idea,** roomy enough to show different kinds of facts, that grows from the first shot to the last. It isn't a series of slides. It needs no introduction: people learn it from the first real moment.
- **The words are about the subject, never the style.** No caption introduces, explains or justifies the picture. If it needs that, find a better picture. The one exception is a few words on what a mark counts, when people need it to read a number.
- **It's full of discoveries.** Like Spotify Wrapped, it answers many different questions about the period: how much, what came top, when it peaked, what changed, what nobody expected. The same measure for ten things is still one stat. A viewer comes away with several things they didn't know, and at least one they'd repeat to a friend.
- **It adds up.** The last shot says something about the whole period that the earlier discoveries earned. It ties them together; it doesn't decide which ones get in. A great stat needs no other reason to be there.
- **A stranger gets it.** Someone who has never heard of the subject can say afterwards what it is and what happened.
- **It looks and sounds finished.** Any frame could be a poster. The music belongs to it.

## What must hold

1. **It looks back over a stretch of time.** The film says which one, and what it shows happened inside it. Anything older is only background. A film about who or what the subject is, with no period, is a portrait, not a Wrapped.
2. **Every word and number is true**, checked at its source. Round so it stays true ("27,000+" only if it's more). If a picture stands for a number, it's the right number.
3. **Nothing private or confidential gets out.** Read [sharing](references/sharing.md) before writing captions.
4. **It's fair**, and gentle where people were hurt.
5. **The user decides who sees it.** Keep the finished film private, even if they told you to just make it.
6. **Made-up data says so,** on the first shot and the last.

Everything else here is advice.

## How it usually goes

`S` is this skill's folder. `W` is a work folder **outside any repo**, because it holds private stats and many frames.

**Tools.** You need to be able to run commands; if you can't, say so and stop. Check for Node, ffmpeg, Python 3 with numpy, and Playwright with Chromium (`npm install -g playwright && npx playwright install chromium`). Set up whatever is missing yourself rather than handing the user steps, but get their OK first, in the opening question.

1. **Settle the subject and dates.** Use what they said. In a repo with nothing else said, it's that project, unless it's this skill's own repo. If there's no subject at all, ask. No dates means the past year: the 12 months up to today, so a film made in January isn't empty. Then ask everything you need in [one short message](#the-opening-question), before any other work.
2. **Find the story.** Gather more than you need from inside the timeframe. If there's too little, say so and offer a longer one, or ask for details. If nobody is there to answer, use a longer one and say so. Look for [different kinds of discoveries](references/facts.md#a-range-of-discoveries), and keep the most surprising of each. Then work out what they add up to: try two or three endings and keep the strongest. This matters more than anything after it. Tell the user what you left out when you show the captions or the finished film. Then ask what shape the subject already has. If something happened, with a turn and an ending, tell it as a story. If it's made of parts people know by name, a tour of those parts may be clearer. Many are a bit of both. Don't leave out big news if that would mislead. [Facts](references/facts.md) covers git history, chat exports, dated lists, metrics and web research.
3. **Find the look.** Study the subject first: a project has a brand, an animal has a habitat, an event has places. Think of a few different ideas, then pick the one that fits only this. [Look](references/look.md) has ways in, and notes on craft.
4. **Write the captions.** Read [clarity](references/clarity.md) first. Call the film "[Subject] Wrapped", such as "World Cup Wrapped" or "Biscuit Wrapped", unless the user wants another name. Use that name wherever the film shows its title, too. A minute holds about ten captions, title included, and one with two sentences counts as two, so give most of them a discovery of their own. Before drawing, write next to each one the question it answers. If most answer the same question, go back and find others. Run up to 90 seconds rather than rush them.
5. **Make it.** `node $S/scripts/film.cjs setup $W`, then write `$W/story.json` and `$W/scene.js`, plus `$W/score.py` for music. [Tool](references/tool.md) explains the parts. [Graphics](references/graphics.md) helps you choose between Three.js, canvas, shaders and others, and covers real photos and video. Draw stills early and often: `film.cjs stills $W`, then look at `$W/sheet.jpg`. Then `film.cjs preview $W` shows the motion.
6. **Check it.** `python3 $S/scripts/check.py $W/story.json`, inside the project if there is one. It catches slips, not meaning, so reread every caption as a stranger would, make sure each moment falls inside the timeframe or is clearly background, and list anything you worked out yourself rather than read.
7. **Show it to fresh eyes.** You know what everything means, so you can't judge whether it's clear. Do the [cold viewing](references/clarity.md) on the preview and fix what it finds. Look at one full-size frame per scene too, and settle every word now: fixing them after the full render means doing it twice. If the user chose to review, show them the captions, stills and preview now and wait for their OK. Do the same for a film about [a real person](references/facts.md#a-person-with-public-work) you looked up, even if they said to just make it. Otherwise carry on.
8. **Finish.** `film.cjs render $W`, `film.cjs encode $W`, then look through the finished film. Ask the user to listen before they share it, since you can't. Send `film.mp4`. If they haven't seen the captions, list them, with anything you worked out, left out or weren't sure of. If you can publish pages, publish `$W/page/` privately and let the user decide who sees it. If `$W` is temporary, offer to keep the story, scene and score somewhere lasting.

## The opening question

Ask once, at the very start, and wait for the answer:

- **Just make it, or review along the way?** Just make it (default) runs to the finished film without stopping. Review stops once, to show the captions and stills before the full render.
- **What timeframe?** The past year is the default. Say which dates that is.
- **Quick, standard or full?** Standard is the default. Give the rough times below.

Make it easy to answer in a word: "go" means all the defaults. Skip what their request already answers: "surprise me" is just make it, "make it quick" is Quick, "movies in 2026" is that calendar year. If nothing is left to ask, start.

Add to the same message only what applies and you can't settle yourself:

- The angle, if a topic is very broad.
- Photos or clips, if it's about a person or their own life, and the [details only they know](references/facts.md#from-memory).
- One OK for everything that needs it: tools to install, a fresh assistant to check the film if your setup lets you start one only when asked, and anything private you'd use.

If nobody is there to answer, use the defaults, pick the angle, leave the private things out, and say so at the end. If the film can't be made without details only they know, stop there instead of making them up. A plain "go" isn't a yes to using something private.

After that, don't stop to ask unless you can't go on without them, or you find you need a yes for something private and the film doesn't work without it.

## Speed or quality

| | Look | Fresh viewers | Roughly |
|---|---|---|---|
| **Quick** | One simple picture that's fast to draw, usually flat 2D. 30 to 60 seconds, four or five discoveries | One | 10 minutes |
| **Standard** (default) | Whatever suits the subject, kept light to draw | One, and a second if the first misread the story | 20 minutes |
| **Full** | As rich as the idea deserves, detailed 3D included | Two to four | 20 to 40 minutes |

**Full isn't the limit.** If they ask for better than that, such as "as good as you can make it", start from Full and keep going past its time and number of viewers. Each round, find the weakest thing in the story, picture, motion or music, fix it, and show the film to someone fresh. Stop when a round finds nothing worth fixing, or at any time or budget they gave. Tell them in the opening question that it takes longer and costs more, and ask for a limit if they want one.

Whatever the speed, the story comes first. Richer pictures on a weaker story lose to a simple film with something to say.

Times are for a 4-core machine with no GPU. Facts, privacy and fairness get the same care at every speed.

**Overlap what doesn't depend on each other.** Write the music while the scene is being drawn, and look up several facts at once. Only the full render needs the machine to itself.

## Changing a film

Change the smallest thing that does it, check stills, then redo only the seconds that changed (`render $W 12-18`) and update the same page. Show the stills first only if the user wants to review. If the last shot looks back over the film, redo that too. For a project, keep its story, scene and score in the repo, e.g. `docs/wrapped/2026/`, so it can be changed later. Never put a personal film in a repo unless the user asks.

Keep one subject's private numbers, brand files and stories out of this folder, so it can be copied to anyone as is.
