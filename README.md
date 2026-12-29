# Project Wrapped

Make a Wrapped of anything. It's like Spotify Wrapped, but for whatever you like: the World Cup, movies, the Epstein files, your dog's year, or a GitHub repo. You get a short film, about a minute long, with its own look and its own music.

It's free and open source. See one at [projectwrapped.com](https://projectwrapped.com).

## Make one

Copy this message, change "the World Cup" to anything you like, and paste it into your AI:

```
Read https://github.com/stuckinaboot/wrapped and make a wrapped of the World Cup
```

**That's it. Your AI sets everything up and makes the film for you.** It asks a quick question or two at the start, and checks with you before installing anything.

**Which AI?** One that can run commands, not just chat. Claude Code is the one we've used, and it's in the Claude desktop app under the Code tab. Others, like Codex or Grok Build, should work but haven't been tried yet. If you try one, [tell us how it went](https://github.com/stuckinaboot/wrapped/issues).

## Good to know

**What can I wrap?** Anything. Your AI looks up topics like the World Cup on the web. For a GitHub repo, give it the link. For something of your own, like your dog's year, tell it a few memories and roughly when they happened.

**Can it use real photos and videos?** Yes. Your AI picks real or made-up images, whichever suits each scene. Tell it if you'd rather have one or the other, or give it your own photos and clips.

**What timeframe does it cover?** The past year, unless you say otherwise. You can just write "movies in 2024".

**How long does it take?** Usually about 20 minutes. Ask for a quick one and it's about 10. Ask for a full one and it adds more detail, and can take up to 40. You can go as high quality as you want: just tell your AI. It takes longer and may cost more, so give it a limit if you have one.

**What does it ask me?** Whether to just make the film or let you review it along the way, what timeframe to cover, and quick, standard or full. Say "go" and it picks for you: just make it, the past year, standard. It skips anything you've already said. It may also ask before using something private, or which angle to take on a very big topic.

**Can I change it afterwards?** Yes. Just say what: "make the ending slower".

**Will it get everything right?** Not always. It's told to check every number and keep private things out, but AI makes mistakes. Watch the film through, with the sound on, before you share it. Your AI can't hear the music it wrote.

## Get featured

Made one you like? Post it on X, YouTube or anywhere else and tag [@AspynPalatnick](https://x.com/AspynPalatnick), or send it there directly. Favorites may be featured on [projectwrapped.com](https://projectwrapped.com).

## Help make it better

Anyone can suggest a change. Open an issue or a pull request. The best ones improve every film, not just one:

- **Say what great looks like, not how to do it.** The skill has no built-in styles, so every film can look different.
- **Fix the cause.** If a film came out badly, change what in the skill led to it.
- **Keep it short.** Your AI reads the instructions for every film.
- **Show it.** Include a film or pictures from before and after, and say which AI and speed you used.

Please don't add private data, or fonts, pictures or music you don't have the right to share.

Everything is in [`.claude/skills/wrapped`](.claude/skills/wrapped). `SKILL.md` has the main instructions, `references/` the details, `scripts/` the tools that make and check the film, and `assets/` the starter files.

## Behind the scenes

Your AI often uses tools like Node, Playwright and ffmpeg to draw the film and put it together. It takes care of those itself, so there's nothing for you to manually install. It may just ask for your OK first.

<details>
<summary><b>For developers: keep it installed as a skill</b></summary>

You don't need this to make a film. It's for people who want to type `/wrapped the World Cup` any time, without pasting the message. With [Node](https://nodejs.org) installed, run:

```
npx skills add stuckinaboot/wrapped -g
```

It asks which AI to add it to. You can also copy the [`.claude/skills/wrapped`](.claude/skills/wrapped) folder yourself:

| AI | Put the folder at | Then type |
|---|---|---|
| Claude Code | `~/.claude/skills/wrapped` | `/wrapped the World Cup` |
| Codex | `~/.agents/skills/wrapped` | `$wrapped the World Cup` |
| Grok Build | `~/.grok/skills/wrapped` | `/wrapped the World Cup` |

You can add a time range and a speed: `/wrapped my-runs.csv 2025-06..2026-03 quick`. In a project's folder, `/wrapped` alone makes a film about that project.

</details>

## For AI assistants

To make a wrapped, download this repo and follow [`.claude/skills/wrapped/SKILL.md`](.claude/skills/wrapped/SKILL.md). Everything you need is there.

## License

Free and open source under the [MIT license](LICENSE), provided as is, with no warranty. Use it at your own discretion. You're responsible for the films you make and share. Not affiliated with Spotify.
