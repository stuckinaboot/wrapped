<div align="center">

<a href="https://projectwrapped.com"><img src="assets/logo.svg" alt="" width="88"></a>

# Project Wrapped

**Make a Wrapped of anything.** Like Spotify Wrapped, for whatever you like.

[Website](https://projectwrapped.com) · [Usage](#usage) · [Questions](#questions) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)

<a href="https://projectwrapped.com"><img src="assets/wrapped-films.webp" alt="Scenes from four films: World Cup Wrapped, Noodle Wrapped, about a dog, GitHub Repos Wrapped and Net Wrapped" width="720"></a>

*Made by an AI with this skill. [Watch Movies Wrapped](https://projectwrapped.com) to see a whole film.*

</div>

The World Cup, movies, the Epstein files, your dog's year, a GitHub repo: name it, and your AI makes a short film about it. It's about a minute long, with its own look and its own music. Free and open source.

## Usage

### Create a Wrapped using the skill

Copy this message, change "the World Cup" to anything you like, and paste it into your AI:

```
Read https://github.com/stuckinaboot/wrapped and make a wrapped of the World Cup
```

That's it. Your AI asks a quick question or two, then sets everything up and makes the film. It checks with you before installing anything.

**Which AI?** One that can run commands, not just chat. We've used Claude Code, which is in the Claude desktop app under the Code tab. Codex and Grok Build should work but haven't been tried yet. If you try one, [tell us how it went](https://github.com/stuckinaboot/wrapped/issues).

### Or install the `/wrapped` command

Do this once, with [Node](https://nodejs.org) installed:

```
npx skills add stuckinaboot/wrapped -g
```

Then type `/wrapped the World Cup` in Claude Code any time. In Codex, it's `$wrapped the World Cup`.

## Questions

**What can I wrap?** Anything. Your AI looks up topics like the World Cup on the web. For a GitHub repo, give it the link. For something of your own, like your dog's year, tell it a few memories and roughly when they happened.

**What timeframe does it cover?** The past year, unless you say otherwise. You can just write "movies in 2024".

**How long does it take?** Usually about 20 minutes, but you can choose between speed and quality. A quick one takes about 10. A full one has more detail and can take up to 40. Or ask for the best your AI can make, which takes longer and may cost more.

**Can it use real photos and videos?** Yes. Your AI picks real or made-up images, whichever suits each scene. Tell it if you'd rather have one or the other, or give it your own photos and clips.

**Is it private?** Yes. When you use this skill, your data is shared only with your AI. Nothing is sent to us, and nobody else sees your film unless you share it. Your AI's own privacy settings still apply, like in any chat. For public topics, your AI also searches the web.

**Can I change it afterwards?** Yes. Just say what: "make the ending slower".

**Will it get everything right?** Usually, yes. Your AI checks its facts and numbers, but it can still make mistakes. Watch your film through, with the sound on, before you share it. Your AI can't hear the music it wrote.

## Get featured

Post your film on X, YouTube or anywhere else and tag [@AspynPalatnick](https://x.com/AspynPalatnick). Favorites may be featured on [projectwrapped.com](https://projectwrapped.com).

## Contribute

Ideas, bug reports and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## For AI assistants

Asked to make a Wrapped? Read [SKILL.md](.claude/skills/wrapped/SKILL.md) and follow it. It covers everything, including what to download.

## License

[MIT](LICENSE), provided as is, with no warranty. You're responsible for the films you make and share. Not affiliated with Spotify.
