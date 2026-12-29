# Project Wrapped

Make a Wrapped of anything. It's like Spotify Wrapped, but for whatever you like: a topic, a place, your year of running, or a GitHub project. You get a short film, about a minute long, with its own look and its own music.

It's free and open source.

## Make one

Copy this message, change the last two words to anything you like, and paste it into your AI:

```
Read https://github.com/stuckinaboot/wrapped and make a wrapped of brown bears
```

That's it. There's nothing to set up first. It asks a quick question or two, then makes your film. If your AI is missing a tool it needs, it asks before installing it.

**Which AI?** One that can run commands, not just chat. Claude Code is the one we've used, and it's in the Claude desktop app under the Code tab. Others, like Codex or Grok Build, should work but haven't been tried yet. If you try one, [tell us how it went](https://github.com/stuckinaboot/wrapped/issues).

## Good to know

**What can I wrap?** Anything. Your AI looks up topics on the web. For something of your own, like your running, give it your data.

**What timeframe does it cover?** The past year, unless you say otherwise. You can just write "movies in 2024".

**How long does it take?** Usually about 20 minutes. Ask for a quick one and it's about 10. Ask for a full one and it adds more detail, and can take up to 40.

**What does it ask me?** Whether to just make the film or let you review it along the way, what timeframe to cover, and quick, standard or full. Say "go" and it picks for you: just make it, the past year, standard. It skips anything you've already said. It may also ask before using something private, or which angle to take on a very big topic.

**Can I change it afterwards?** Yes. Just say what: "make the ending slower".

**Will it get everything right?** Not always. It's told to check every number and keep private things out, but AI makes mistakes. Watch the film through, with the sound on, before you share it. Your AI can't hear the music it wrote.

## Get featured

Made one you like? Post it on X, YouTube or anywhere else and tag [@AspynPalatnick](https://x.com/AspynPalatnick), or send it there directly. Favorites may be featured on the Project Wrapped website.

## Help make it better

Anyone can suggest a change. Open an issue or a pull request. The best ones improve every film, not just one:

- **Say what great looks like, not how to do it.** The skill has no built-in styles, so every film can look different.
- **Fix the cause.** If a film came out badly, change what in the skill led to it.
- **Keep it short.** Your AI reads the instructions for every film.
- **Show it.** Include a film or pictures from before and after, and say which AI and speed you used.

Please don't add private data, or fonts, pictures or music you don't have the right to share.

Everything is in [`.claude/skills/wrapped`](.claude/skills/wrapped). `SKILL.md` has the main instructions, `references/` the details, `scripts/` the tools that make and check the film, and `assets/` the starter files.

<details>
<summary><b>For developers: install it as a skill, and what it runs on</b></summary>

You don't need any of this to make a film.

**Keep it installed.** This is for people who want to type `/wrapped brown bears` any time, without pasting the message. With [Node](https://nodejs.org) installed, run:

```
npx skills add stuckinaboot/wrapped -g
```

It asks which AI to add it to. You can also copy the [`.claude/skills/wrapped`](.claude/skills/wrapped) folder yourself:

| AI | Put the folder at | Then type |
|---|---|---|
| Claude Code | `~/.claude/skills/wrapped` | `/wrapped brown bears` |
| Codex | `~/.agents/skills/wrapped` | `$wrapped brown bears` |
| Grok Build | `~/.grok/skills/wrapped` | `/wrapped brown bears` |

You can add a time range and a speed: `/wrapped my-runs.csv 2025-06..2026-03 quick`. In a project's folder, `/wrapped` alone makes a film about that project.

**What it runs on.** The film is drawn wherever your AI runs its commands, on your computer or in the cloud. That needs Node, [ffmpeg](https://ffmpeg.org), Python 3 with numpy, and Playwright with Chromium. Your AI can install what's missing. To install Playwright yourself:

```
npm install -g playwright && npx playwright install chromium
```

</details>

## For AI assistants

If someone sent you here to make a wrapped, download this repo outside any project, read `.claude/skills/wrapped/SKILL.md`, and follow it for the subject they named. If they didn't name one, ask. If you can't run commands, tell them and stop. Ask before installing anything that's missing.

```
git clone --depth 1 https://github.com/stuckinaboot/wrapped
```

## License

Free and open source under the [MIT license](LICENSE), provided as is, with no warranty. Use it at your own discretion. You're responsible for the films you make and share. Not affiliated with Spotify.
