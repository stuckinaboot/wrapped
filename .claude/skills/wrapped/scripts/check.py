"""Check a finished story: flag leaks, and numbers that lack a source or are rounded unfairly.

check.py <story.json>   (run it inside the project, if there is one)
"""
import datetime, json, pathlib, re, subprocess, sys, urllib.parse
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from history import commits, git

PRIVATE = {
    "email": r"\b[\w.+-]+@[\w-]+\.\w+",
    "wallet or contract address": r"0x[0-9a-fA-F]{6,}",
    "issue or PR number": r"#\d+",
    "code path or identifier": r"\w+_\w+|\w+\.(ts|tsx|js|py|sol|md|json)\b|\b\w+/\w+/\w+",
    "possible IP or security detail": r"\b(prompts?|algorithm|architecture|secret|api key|private key|vulnerab\w+|exploit\w*|ssrf|rate limit\w*|heuristics?|weights|scoring formula)\b",
    "possible business or unreleased detail": r"\b(revenue|profit|margins?|runway|fundrais\w+|roadmap|unreleased|upcoming|coming soon|next year|stealth|acquisition)\b",
}
EXPOSED = {k: PRIVATE[k] for k in ("email", "wallet or contract address")}
# Extra rules for "anonymous": true, where the film must not point at the project at all.
ANONYMOUS = {
    "URL or domain": r"https?://|\b\w+\.(com|net|org|io|dev|app|lol|xyz)\b",
    "date": r"\b(jan|feb|mar|apr|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d|\d{4}-\d\d",
    "handle or ticker": r"[@$][A-Za-z]\w+",
}
# Extra rules for "personal": true. Broad themes are fine; anything that says something about a life is not.
PERSONAL = {
    "health": r"\b(health|doctor|therap\w+|anxi\w+|depress\w+|diagnos\w+|medic\w+|symptoms?|pregnan\w+|surgery|illness|weight loss|adhd|autis\w+|cancer)\b",
    "money or legal": r"\b(debt|salary|loans?|mortgage|tax(es)?|bankrupt\w*|lawsuit|lawyer|visa|immigration)\b",
    "relationships": r"\b(divorce\w*|break-?up|dating|husband|wife|girlfriend|boyfriend|partner|ex)\b",
    "work or school detail": r"\b(boss|manager|coworkers?|clients?|fired|laid off|resign\w*|quit|grades?|interviews?)\b",
    "belief or identity": r"\b(relig\w+|politic\w+|vot(e|ed|ing)|gay|lesbian|trans(gender)?)\b",
}
# For "topic": true, a film about something in the world. Say what happened and who says so; don't take a side.
TOPIC = {
    "loaded word, say it plainly": r"\b(regimes?|thugs?|evil|heroic|heroes|brutal|savage|barbaric|disastrous|glorious|shameful|radical|extremists?|so-called|slammed|crushed|humiliat\w+|landslide|witch hunt|corrupt|invaders?|freedom fighters?|terrorists?)\b",
    "prediction": r"\b(will|going to|soon|inevitabl\w+|about to)\b",
    "certainty that needs a source": r"\b(the best|the worst|unprecedented|ever|never|everyone|nobody|always)\b",
}
UNITS = {"thousand": 1e3, "k": 1e3, "million": 1e6, "m": 1e6, "billion": 1e9, "b": 1e9, "trillion": 1e12, "t": 1e12}
YEAR = r"(?:19|20)\d\d"
NUMBER = r"\d(?:[\d,]*\d)?(?:\.\d+)?"

MONTH = r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?"
DAY = r"(\d\d?)(?:st|nd|rd|th)?"
# Only dates with a year: in "In March 28 people left", 28 is a count.
FULL_DATE = rf"\b(?:{MONTH} {DAY},? ({YEAR})|{DAY} {MONTH},? ({YEAR}))\b(?![,.]?\d)"

def without_dates(text, sourced, as_of):
    """Drop full dates, whose day isn't a figure, if the card has sources or it's the day the facts were checked."""
    def drop(m):
        month, day, year = m.group(1, 2, 3) if m.group(1) else m.group(5, 4, 6)
        try:
            date = datetime.datetime.strptime(f"{year} {month[:3]} {day}", "%Y %b %d").date()
        except ValueError:
            return m.group(0)
        return " " if sourced or date.isoformat() == as_of else m.group(0)
    return re.sub(FULL_DATE, drop, text, flags=re.I)

SMALL = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
UNDER_100 = rf"(?:(?:{'|'.join(TENS)})(?:[- ](?:{'|'.join(list(SMALL)[1:10])}))?|{'|'.join(sorted(SMALL, key=len, reverse=True))})"
BIG = "thousand|million|billion|trillion"
# "one" and "a" count only before a unit: "one million", not "one of them". "Billions" means at least two of them.
WORDS = rf"\b(?:(?P<many>(?:(?:tens|dozens|hundreds|thousands) of )?(?:dozens|hundreds|thousands|millions|billions|trillions))|(?P<a>an?|{UNDER_100})(?P<unit> dozen| hundred)?(?: and (?P<rest>{UNDER_100}))?(?P<big> (?:{BIG}))?)\b"

def in_digits(m):
    """'twenty-four' as '24', 'three hundred' as '300', 'two million' as '2 million', 'billions' as 'over 2 billion'. None if it isn't a figure."""
    if m["many"]:
        *size, unit = m["many"].lower().split(" of ")
        n = {"tens": 20, "dozens": 24, "hundreds": 200, "thousands": 2000}
        return f"over {n[size[0]] if size else 2} {unit[:-1]}" if unit[:-1] in UNITS else f"over {n[unit]}"
    first = m["a"].lower()
    if first in ("a", "an", "one", "zero") and not (m["unit"] or m["big"]):
        return None
    small = lambda w: sum(TENS.get(p, SMALL.get(p, 0)) for p in re.split(r"[- ]", w.lower()))
    n = (1 if first in ("a", "an") else small(first)) * {" dozen": 12, " hundred": 100}.get((m["unit"] or "").lower(), 1)
    return f"{n + small(m['rest'])}{m['big'] or ''}" if m["rest"] and m["unit"] else f"{n}{m['big'] or ''}" + (f" and {m['rest']}" if m["rest"] else "")

def digits(text):
    return re.sub(WORDS, lambda m: in_digits(m) or m.group(0), text, flags=re.I)

def as_number(text):
    text = digits(text)
    if not re.search(NUMBER, text):
        sys.exit(f"\"{text}\" is listed as a figure, but there's no number in it")
    return float(re.search(NUMBER, text).group(0).replace(",", ""))

def fair(value, actual):
    """Does the wording match the real number? 'More than'/'+' must not exceed it, 'nearly' must not be below it."""
    n, low = as_number(value), digits(value).lower()
    size = UNITS.get((re.search(NUMBER + r"\s*([a-z]*)", low).group(1)), 1)
    if actual >= size / 2 and size > 1:  # "$640 million" may be backed by 641059523 or by 641.06
        actual /= size
    if "+" in low or re.search(r"more than|over|passed", low):
        return n <= actual
    if re.search(r"nearly|almost", low):
        return actual <= n <= actual * 1.05
    if re.search(r"about|around", low):
        return abs(n - actual) <= actual * 0.05
    number, _, unit = re.match(r"\D*(" + NUMBER + r")(\s*)(.*)", low).groups()
    places = len(number.partition(".")[2])  # 585 or 63% may stand for 585.42 or 62.7%
    rounded = n in (round(actual, places), int(actual * 10 ** places) / 10 ** places)
    if re.match(r"(k|m|b|t|thousand|million|billion|trillion)\b", unit):  # "$968 million" for 968,026,969, but not "2 million" for 1.9 million
        return rounded and abs(n - actual) <= actual * 0.01
    return rounded

def wording(value, card_text):
    """The value with the word before it on screen, so 'over' counts even if it isn't part of the value."""
    before = re.search(r"(more than|over|passed|nearly|almost|about|around)\s+" + re.escape(value), card_text, re.I)
    return before.group(0) if before else value

def in_repo():
    return subprocess.run(["git", "rev-parse"], capture_output=True).returncode == 0

def repo_names():
    names = set(git("shortlog", "-sn", "HEAD").split()) | {p for f in git("ls-files").splitlines() for p in f.split("/")[:-1][:3]}
    names |= {m.group(1) for r in commits() for m in [re.match(r"(?:\w+\()?([\w .-]{3,30}?)\)?:", r[2])] if m}
    for remote in git("remote").split():
        path = re.sub(r"^\w+://[^/]*/|^[^/]*:", "", git("remote", "get-url", remote).strip())
        names |= set(re.sub(r"\.git$", "", path).split("/"))
    return names | {re.sub(r"[-_ ]+", sep, n) for n in names for sep in (" ", "-", "")}

def private_link(link):
    """Links are shown on the film's page: no logins, tokens, addresses inside a company, or people's emails."""
    try:
        url = urllib.parse.urlsplit(link)
        host = url.hostname or ""
    except ValueError:
        return True
    keys = " ".join(k for k, _ in urllib.parse.parse_qsl(f"{url.query}&{url.fragment}", keep_blank_values=True))
    return bool(url.username or url.password or "." not in host or re.search(r"\.(local|internal|corp|lan|home|test)$", host)
        or re.fullmatch(r"[\d.]+|\[.*", host) or re.search(r"token|key|sig|auth|session|secret|passw|email|invite", keys, re.I)
        or re.search(PRIVATE["email"], urllib.parse.unquote(link)))

def hide(link):
    return re.sub(r"[?#].*", "?...", re.sub(r"//[^/@]*@", "//...@", link))

def topic_gaps(story, cards):
    """Every claim in a topic film needs links behind it, and a hard subject needs the quiet tone decided on purpose."""
    gaps = [] if re.fullmatch(r"\d{4}-\d\d-\d\d", story.get("asOf", "")) else ["asOf: add the date the facts were checked, like 2026-03-14"]
    if story.get("tone") not in ("bright", "quiet"):
        gaps.append("tone: choose bright or quiet. Use quiet if people were hurt, or the subject divides people")
    for card in cards:
        name = f"\"{' '.join(card['lines'])}\""
        links = card.get("sources", [])
        if any(not re.match(r"https?://[^\s/]+\.[^\s/]+", link) for link in links):
            gaps.append(f"source isn't a link: {name}")
        sites = {re.sub(r"^https?://(www\.)?|/.*$", "", link) for link in links}
        if card.get("claim", True) and not links:
            gaps.append(f"no sources: {name} (add \"claim\": false if it doesn't state a fact)")
        elif (card.get("stat") or card.get("facts")) and len(sites) < 2 and not card.get("primary"):
            gaps.append(f"a number needs two separate sites, or \"primary\": true if the link is where the number comes from: {name}")
    return gaps

def check(path):
    story = json.load(open(path))
    anonymous, personal = story.get("anonymous", False), story.get("personal", False)
    topic = story.get("topic", False)
    cards = story.get("cards") or [*story["chapters"], *({"claim": False, **(c if isinstance(c, dict) else {"lines": c})} for c in story["finale"])]
    shown = lambda c: " ".join([*c["lines"], c.get("sub", ""), *([c["stat"]["value"], c["stat"]["label"]] if c.get("stat") else [])])
    if any(not isinstance(link, str) for card in cards for link in card.get("sources", [])):
        sys.exit("sources must be a plain list of links: \"sources\": [\"https://...\"]. \"primary\": true goes on the card.")
    text = " | ".join([story["title"], str(story.get("period", "")), story.get("tagline", ""), story.get("description", ""), story.get("credit", ""), *map(shown, cards)])
    found = [f"{label}: {m.group(0)}" for label, rx in {**(EXPOSED if topic and not anonymous else PRIVATE), **(ANONYMOUS if anonymous or personal else {}), **(PERSONAL if personal else {}), **(TOPIC if topic else {})}.items() for m in re.finditer(rx, text, re.I)]
    for card in cards:
        facts = [*([card["stat"]] if card.get("stat") else []), *card.get("facts", [])]
        for f in facts:
            if not (f.get("source") or card.get("sources")) or not isinstance(f.get("actual"), (int, float)):
                found.append(f"no source or actual figure: {f['value']}")
            elif not fair(wording(f["value"], shown(card)), f["actual"]):
                found.append(f"misleading rounding: \"{f['value']}\" for {f['actual']}")
        backed = {as_number(f["value"]) for f in facts}
        plain = shown(card)
        for name in [*story.get("names", []), *filter(None, [story.get("period")])]:
            plain = re.sub(re.escape(name), "", plain, flags=re.I)
        plain = without_dates(plain, card.get("sources"), story.get("asOf"))
        for m in re.finditer(WORDS, plain, re.I):
            if in_digits(m) and as_number(m.group(0)) not in backed:
                found.append(f"number with nothing behind it: {m.group(0)}")
        dated = lambda n: re.fullmatch(YEAR, n) and card.get("sources")  # a year on a sourced card is a date
        found += [f"number with nothing behind it: {n}" for n in re.findall(NUMBER, plain) if as_number(n) not in backed and not dated(n) and not (card.get("claim") is False and n in str(story.get("period", "")))]
    if topic and anonymous:
        found.append("topic can't be combined with anonymous: choose one")
    found += [f"private-looking link: {hide(link)}" for link in [*(l for card in cards for l in card.get("sources", [])), *story.get("images", [])] if private_link(link)]
    if topic:
        found += topic_gaps(story, cards)
    if anonymous and not in_repo():
        found.append("project names not checked: run this inside the project's repo")
    elif anonymous:
        common = {"city", "film", "brand", "claude", "claude wrapped", "wrapped", "agents", "agent", "tools", "public", "profiles", "feeds", "chat", "docs", "test", "tests", "fix", "feat", "app", "the", "and", "new"}
        found += [f"matches a name in this repo: {n}" for n in sorted({n.lower().strip() for n in repo_names()}) if len(n) > 2 and n not in common and re.search(rf"\b{re.escape(n)}\b", text.lower())]
    print("\n".join(found) if found else "Nothing flagged. Still read every caption as a stranger would.")
    sys.exit(bool(found))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check(sys.argv[1])
