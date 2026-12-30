# Finding the facts

## Local first

The repo, the export or the file the user gave you is enough for most films, except topics.

| | Going online |
|---|---|
| **Project** | Fine for public facts about this project: its live site, package downloads, GitHub, chain data. Go to the source itself. A web search can help find it, but a number from an article or a search result isn't a source. |
| **Topic** | Yes, that's where the facts are. Open the pages; see below. |
| **Person** | Don't. Use only what they gave you, and don't look them up. The one exception is [a person with public work](#a-person-with-public-work). |
| **Anonymous project** | Don't, unless the user agrees: a lookup can reveal the project. |


Never put anything private in a search or a web address: names, emails, chat titles, unreleased work.

## Read the year

Both scripts take any range of 12 days or more: `2026`, `2025-06..2026-03`, `2024..2026`, or `2025-06..` up to today. For the past year, start the day after this date last year: on 14 March 2026, that's `2025-03-15..`. They print totals and the shape of the period in 12 parts.

**A project.** `python3 $S/scripts/history.py 2026 > $W/private-stats.txt`, run inside the repo. If it warns about a shallow clone, fetch the history it names and rerun. Read all the commit titles; the themes are in there. Look at the repo's folders too: if it also holds side projects, leave their folders out of the count: `history.py 2026 playground experiments`. It counts everyone's commits. Add `--by <name>` only if the film is about one person's work, or about work done with an AI: `--by claude` keeps commits it wrote or is credited in. For a repo given as a link, `git clone --filter=blob:none` it outside any repo first.

**A year with AI.** `python3 $S/scripts/activity.py 2026 <export> --tz <their time zone>`

1. Get the data. In ChatGPT or Claude, the user asks for a data export in the settings and gets a download link by email; pass the `.zip` as it is. Claude Code keeps sessions in `~/.claude/projects`, but only 30 days of them by default.
2. Start with the counts. They come from dates alone. Tell the user that the script runs on their machine, but that you see whatever it prints.
3. For themes, ask in the opening message: "What did you use it for this year?" That may be all you need.
4. Only if they agree there, rerun with `--titles` and suggest 4-6 broad themes for them to choose from. If they don't answer, leave themes out. Titles can be very personal, so don't repeat sensitive ones back.
5. Don't open the messages themselves unless the user asks you to.

Only read exports that belong to the user. If the data covers part of the year, say so in the film ("Since June") or ask for the rest.

**Anything with dates.** `python3 $S/scripts/activity.py 2026 runs.csv --date Start`. It finds the date column itself if you leave out `--date`. Turn other sources into a CSV first, with one row per run, book or photo.


## From memory

Some subjects exist only in the user's head: their dog's year, a trip, a baby's first year. If they gave no details, ask for them in the opening message: three to five memories, roughly when each happened, what the subject looks like, and any names to use. Make it easy: rough dates and half sentences are fine, and so are photos, clips or notes.

- **Never make anything up:** no invented events, dates, numbers, breeds or quirks. "In spring" is better than a guessed day. If the picture has to show something they didn't mention, such as the dog's colour, keep it plain.
- **Few details make a shorter film,** not a padded one. One small, true thing is worth more than a general line that fits anyone.
- Their word is the source. Write "told by the user" as the `source` of a number.

## A person with public work

If the user asks for a film about someone known for their work, such as a scientist, an artist or an athlete, you can look up that work.

- **Be sure it's them.** Names repeat, so match at least two things, such as their field and their own site. If you can't, ask.
- **Only what they published or did professionally,** in the timeframe. Leave out home, family, health, whereabouts and anything they didn't make public themselves, even if it's easy to find. If all you find is private life, stop and tell the user.
- **The user sees the captions before the full render,** in every mode. If nobody is there, finish it, keep it private and say it still needs their OK.
- Set both `topic` and `personal`, so the check looks at sources and privacy.

## Find the numbers

Ask what the project exists to do, or what the person would be proud of, then count that. For a project, read the README, docs and main features first.

| Project | Likely numbers |
|---|---|
| Web or mobile app | Signups, things created, features shipped, page speed before and after |
| Library or CLI | Downloads, dependents, releases |
| Open source | Contributors, issues closed, stars gained |
| Onchain protocol | Messages or transactions, wallets, contracts, data stored |
| API or platform | Requests served, integrations, uptime |
| Year with AI | Chats, messages sent, active days, longest streak, busiest month |
| Anything with dates | How many, the longest streak, the busiest month, one total that matters (km, pages) |

- **Public sources first:** chain data, package registries, the GitHub API, the public site. Ask in the opening message before reading private analytics or a production database, and before showing anything from them. Without a yes, leave them out.
- **Count the timeframe only.** Subtract the total from the day before it starts, or filter by date.
- **Look behind each number** before trusting it: how much is bots, one big user, or one big day? Say what you found. Wallets and accounts aren't people.
- **Leave out what misleads.** If activity fell, show a total and don't imply growth.
- **Pick a range,** not the same measure again and again: see [below](#a-range-of-discoveries). If the user is reviewing, show them the candidates with the captions. Either way, tell them how each number was counted and what could mislead.
- **Save the counting script** next to the story so the numbers can be checked and rerun next year.


## A range of discoveries

Spotify Wrapped doesn't only say how many minutes you listened. It ranks your top five, shows how they moved month by month, tells you where you stand among other fans, and gives your taste an age. Look for the same variety in any subject:

- **How much:** a total, made easy to picture.
- **What came top:** a ranking, such as a top five, and who just missed it.
- **When:** the biggest day, the busiest month, the longest streak.
- **What changed:** a climb, a fall, an overtaking, this year against last.
- **How it compares:** a share, or where it stands among others.
- **What nobody expected:** a first, a record, an oddity, two facts that seem to clash.
- **What it was like:** a playful summary worked out from the real figures, with the way you got it clear.

A minute has room for about six to eight, using several different measures. For movies, that could be ticket sales, but also the longest film, the most common genre, the biggest flop and the best return on its budget. The data often needs a second source, or a count of your own.

- **Go for surprise, not coverage.** Skip a kind that has nothing good. Never stretch a weak or shaky number to fill a gap.
- **A ranking needs the whole field.** Say what it ranks by, use one source and one date for all of it, and check that nothing is missing.
- **When there are few numbers,** as in a film from memory, use different kinds of moments instead: a first, a favourite, a worst day. Don't invent figures.
- **On serious subjects,** never rank or play with harm to people. Vary the questions instead: what happened, when, who decided, what changed.

## Topics

Someone will treat this film as true, so the bar is higher.

**Facts**
1. Search for the main events and numbers in the range. Collect at least twice what you need, on [different questions](#a-range-of-discoveries), then choose. Look for the figure that complicates the headline too, such as more trees planted but less forest. It's often the real story, and leaving it out can mislead.
2. **Open every page you cite** and find the exact sentence behind each number. Saving the page's text and searching it is quickest. Search and fetch summaries get numbers and dates wrong. If a page won't open, find another or drop the claim.
3. Prefer whoever produced the figure: an agency, a study, an official count. Otherwise use two sites that got it separately, not two copies of one report. A news story quoting that agency or company counts as the source if the caption says whose figure it is.
4. Check the dates: did it happen inside the range, and is it a calendar or a fiscal year? Say what a record is a record for.
5. Put the links in `sources` on every card. They're listed under the player on the film's page. If the link is where the number comes from, add `"primary": true`; otherwise two sites are needed. If a card makes two claims, back up both. Check that the film's own numbers agree with each other too, because viewers do the sums. A claim about a group must be true of everyone in it.
6. If you worked something out rather than read it, like "goal 308", tell the user.
7. If the figures cover only one place, such as the US, say so on screen.
8. Set `asOf` to the day you checked. If the story is still going, say so in the film.

If sources disagree, or measure slightly different things, use a range, say whose number it is ("UN estimate"), or leave it out. Never pick the most dramatic one.

**Fairness.** For politics, conflicts and anything people argue about:
- Say what happened, not who was right. Each side should recognise the film as fair.
- Choose chapters that don't all favour one side, and use neutral names for people, places and groups.
- Don't make it an ad for or against a candidate, party or country. Offer a neutral version instead.
- Don't use flags, party logos or emblems.
- Give both accounts when they conflict, at the same size. If that makes the film longer, cut an event, not one of the accounts.
- If the year's main result favours one side, say it plainly and once. Don't invent a balance.
- Ask the cold viewer to watch it as someone from each side, and say what they'd object to.
- Plain team or party colours are fine for results, and mean only that: don't use them for ticks, crosses or highlights. Give the losing side its due, and don't draw real people.

**Tone.** If people were hurt, or the subject divides people, set `"tone": "quiet"`: quiet music and no showmanship. Then also:
- If the film is mainly about people dying, such as a war or a disaster, use a plain title, "The Iran War, 2026" rather than "Iran War Wrapped". Other serious subjects keep the usual name.
- Never let a light, a dot or a picture stand for the dead.
- Give casualty figures in a caption line, never as the big number, and as a sourced range unless the count is small and undisputed.
- End without a joke or a cheer. Choose a picture that suits the subject; most cheerful ones won't.
