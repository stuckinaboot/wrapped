# Project Wrapped

Spotify Wrapped, but for anything.

`/wrapped` is a free, open source skill for AI agents. Tell it a subject and it makes a short film about that subject's year, about a minute long, with original music and a look invented for it.

It works for a GitHub repo, your year of running, a person, a place, or any topic in the world.

```
/wrapped                          the project you're in, over the past year
/wrapped movies in 2026
/wrapped brown bears
/wrapped my-runs.csv 2025
/wrapped the World Cup quick
```

## Install

```bash
npx skills add stuckinaboot/wrapped -g
```

This uses the open source [skills](https://github.com/vercel-labs/skills) installer, which asks which agent to install it for. Leave out `-g` to install it only in the project you're in.

To install by hand, copy the [`.claude/skills/wrapped`](.claude/skills/wrapped) folder to where your agent looks for skills:

| Agent | Folder | Start it with |
|---|---|---|
| Claude Code | `~/.claude/skills/wrapped` | `/wrapped` |
| Codex | `~/.agents/skills/wrapped` | `$wrapped` |
| Grok Build | `~/.grok/skills/wrapped` | `/wrapped` |

So far it has only been used to make films in Claude Code. The folders for the others come from their own docs. If you try one, please [open an issue](https://github.com/stuckinaboot/wrapped/issues) and say how it went.

### What it needs

The film is drawn on your own computer, so your agent has to be able to run commands there. You need:

- [Node](https://nodejs.org)
- Playwright with Chromium: `npm install -g playwright && npx playwright install chromium`
- [ffmpeg](https://ffmpeg.org)
- Python 3 with numpy

You can also ask your agent to install what's missing.

## Use it

```
/wrapped <subject> [time range] [quick | standard | full]
```

The time range is the past year, meaning the 12 months up to today, unless you give another, such as `2024` or `2025-06..2026-03`.

It starts with one short question: should it just make the film or let you review along the way, what timeframe, and how fast? Say "go" for the defaults: just make it, the past year, standard speed. If your request already says, it won't ask.

| | What you get | Roughly |
|---|---|---|
| **Quick** | One simple picture, two to five things | 10 minutes |
| **Standard** (default) | Whatever suits the subject, kept light to draw | 20 minutes |
| **Full** | As rich as the idea deserves, detailed 3D included | 20 to 40 minutes |

Those times are from a 4-core machine with no graphics card.

If you choose to review, you see the captions and some stills before the full film is drawn. If not, you get the finished film and a list of its captions. To change something afterwards, just say what: `/wrapped make the ending slower`.

Listen to the film before you share it. The agent writes the music but can't hear it.

## What it aims for

- **One point per film.** It isn't a list of highlights.
- **True.** The skill tells the agent to check every number at its source, and to label made-up data.
- **Private things stay private.** It tells the agent what to leave out of films about people and projects. Check the film yourself too before you share it.

## Get featured

Made one you like? Post it on X, YouTube or anywhere else and tag [@AspynPalatnick](https://x.com/AspynPalatnick), or send it there directly. Favourites may be featured on the Project Wrapped website.

## Contribute

Improvements are welcome. Open an issue or a pull request. The most useful ones make every film better:

- **Describe goals, not recipes.** The skill says what great looks like and leaves the agent room to invent. It has no built-in styles.
- **Fix the cause.** If a film came out badly, change what in the skill led to it, but avoid rules that fit only one film.
- **Keep it short.** The agent has to read it for every film.
- **Show it.** Include a film or stills from before and after, and say which agent and speed you used.

Please don't add private data, or fonts, pictures or music you don't have the right to share.

| In [`.claude/skills/wrapped`](.claude/skills/wrapped) | |
|---|---|
| `SKILL.md` | The goals, the firm rules and the usual steps |
| `references/` | Facts, privacy, look, clarity, graphics and the film tool |
| `scripts/` | Reads the data, draws and encodes the film, checks the captions |
| `assets/` | The starter scene and the page that plays the film |

## License

Free and open source under the [MIT license](LICENSE), provided as is, with no warranty. Use it at your own discretion. You're responsible for the films you make and share. Not affiliated with Spotify.
