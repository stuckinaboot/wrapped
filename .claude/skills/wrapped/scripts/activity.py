"""Private counts from anything with dates: chat exports, Claude Code sessions, or a CSV.

activity.py <range> <source> [--titles] [--tz America/New_York] [--date COLUMN] [--title COLUMN]

<range>   2026, 2025-06..2026-03, 2024..2026, or 2025-06.. up to today
<source>  a ChatGPT or Claude export (.zip, its folder, or conversations.json),
          a Claude Code folder (~/.claude/projects), or a .csv/.json list with a date in each row

Prints counts only. --titles also lists titles, which are personal: ask first.
Message text is never printed or saved. This script sends nothing anywhere, but whatever it prints is seen by the assistant running it.
"""
import argparse, collections, csv, datetime, io, json, pathlib, statistics, sys, zipfile, zoneinfo
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from summary import DAY, parse_range, summarize

Item = collections.namedtuple("Item", "start title sent")  # sent: times the person wrote a message

def moment(value, tz):
    """Epoch seconds or milliseconds, or ISO text, as local time. None if it isn't a date."""
    if value in (None, ""):
        return None
    try:
        n = float(value)
        return datetime.datetime.fromtimestamp(n / 1000 if n > 1e11 else n, tz) if n > 1e8 else None
    except (TypeError, ValueError):
        pass
    try:
        d = datetime.datetime.fromisoformat(str(value).strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d.astimezone(tz) if d.tzinfo else d.replace(tzinfo=tz)

def times(values, tz):
    return [m for m in (moment(v, tz) for v in values) if m]

def chatgpt(c, tz):
    nodes = [n.get("message") or {} for n in (c.get("mapping") or {}).values()]
    sent = [m.get("create_time") for m in nodes if (m.get("author") or {}).get("role") == "user" and not (m.get("metadata") or {}).get("is_visually_hidden_from_conversation")]
    return Item(moment(c.get("create_time"), tz), c.get("title") or "", times(sent, tz))

def claude(c, tz):
    sent = [m.get("created_at") for m in c.get("chat_messages") or [] if m.get("sender") == "human"]
    return Item(moment(c.get("created_at"), tz), c.get("name") or "", times(sent, tz))

def chats(rows, tz):
    out = []
    for c in rows:
        reader = chatgpt if "mapping" in c else claude if "chat_messages" in c else None
        if not reader:
            sys.exit("This export isn't in a format I know. Fields in the first conversation: " + ", ".join(sorted(c)))
        out.append(reader(c, tz))
    return [i for i in out if i.sent]  # opened but never used

def typed(row):
    """A Claude Code line the person wrote, not a tool result or an automatic note."""
    content = (row.get("message") or {}).get("content")
    if row.get("type") != "user" or row.get("isMeta") or row.get("isSidechain") or "toolUseResult" in row:
        return False
    text = content if isinstance(content, str) else " ".join(p.get("text", "") for p in content or [] if p.get("type") == "text")
    return bool(text.strip()) and not text.lstrip().startswith(("<", "[Request interrupted", "[SYSTEM NOTIFICATION", "This session is being continued"))

def sessions(folder, tz):
    found = {}
    for file in folder.rglob("*.jsonl"):
        for line in file.open(encoding="utf-8", errors="replace"):
            try:
                row = json.loads(line)
            except ValueError:
                continue
            s = found.setdefault(row.get("sessionId") or file.stem, {"title": "", "sent": []})
            s["title"] = row.get("aiTitle") or s["title"]
            if typed(row):
                s["sent"].append(row.get("timestamp"))
    items = [(s["title"], sorted(times(s["sent"], tz))) for s in found.values()]
    return [Item(sent[0], title, sent) for title, sent in items if sent]

def table(rows, tz, date, title):
    if not rows:
        sys.exit("The file has no rows.")
    date = date or next((k for k in rows[0] if times([rows[0][k]], tz)), None)
    if date not in rows[0]:
        sys.exit(f"Which column holds the date? Pass --date. Columns: {', '.join(rows[0])}")
    items = [Item(moment(r.get(date), tz), str(r.get(title) or "") if title else "", []) for r in rows]
    bad = sum(not i.start for i in items)
    if bad:
        print(f"WARNING: {bad} of {len(items)} rows have no date I can read in \"{date}\", so they aren't counted.\n")
    return [i for i in items if i.start]

def is_chat_file(name):
    base = pathlib.PurePosixPath(name).name
    return base.startswith("conversations") and base.endswith(".json")

def load(path, tz, date, title):
    if path.is_dir():
        files = sorted(p for p in path.rglob("*.json") if is_chat_file(p.name))
        return ("conversations", chats([c for f in files for c in json.loads(f.read_text("utf-8"))], tz)) if files else ("sessions", sessions(path, tz))
    if path.suffix == ".zip":
        with zipfile.ZipFile(path) as z:
            names = sorted(n for n in z.namelist() if is_chat_file(n))
            if not names:
                sys.exit("No conversations file in this zip. Is it the chat export?")
            return "conversations", chats([c for n in names for c in json.loads(z.read(n))], tz)
    if path.suffix == ".csv":
        return "entries", table(list(csv.DictReader(io.StringIO(path.read_text("utf-8-sig")))), tz, date, title)
    rows = json.loads(path.read_text("utf-8"))
    if not isinstance(rows, list):
        sys.exit("Expected a list of entries in this file.")
    if rows and ("mapping" in rows[0] or "chat_messages" in rows[0]):
        return "conversations", chats(rows, tz)
    return "entries", table(rows, tz, date, title)

def lengths(chats, first, last):
    """Messages the person sent per chat, by the month the chat began."""
    months = {}
    for c in chats:
        months.setdefault(f"{c.start:%Y-%m}", []).append(sum(first <= t.date() <= last for t in c.sent))
    print("Messages sent per chat, by month:")
    for month, counts in months.items():
        print(f"  {month}: {len(counts)} chats, average {sum(counts) / len(counts):.1f}, middle {statistics.median(counts):g}, longest {max(counts)}")

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("range"); p.add_argument("source", type=pathlib.Path)
    p.add_argument("--titles", action="store_true"); p.add_argument("--tz"); p.add_argument("--date"); p.add_argument("--title")
    a = p.parse_args()
    first, last = parse_range(a.range)
    tz = zoneinfo.ZoneInfo(a.tz) if a.tz else datetime.datetime.now().astimezone().tzinfo
    kind, items = load(a.source.expanduser(), tz, a.date, a.title)
    if not items:
        sys.exit("Nothing with a date found.")
    oldest = min(i.start for i in items).date()
    mine = sorted((i for i in items if first <= i.start.date() <= last), key=lambda i: i.start)
    sent = [t for i in items for t in i.sent if first <= t.date() <= last]
    if not mine:
        sys.exit(f"No {kind} in {a.range}")
    if kind != "entries" and oldest > first + 6 * DAY:
        why = " Claude Code deletes sessions after 30 days unless cleanupPeriodDays is set higher." if kind == "sessions" else ""
        print(f"WARNING: nothing before {oldest}, so this may not cover the whole range.{why} Ask, and don't claim the full range if it isn't.\n")
    print(f"{kind.capitalize()}: {len(mine)}")
    if sent:
        print(f"Messages sent: {len(sent)}")
        lengths(mine, first, last)
    summarize([i.start for i in mine], [*(i.start for i in mine), *sent], first, last)
    print("Times are in:", a.tz or f"this machine's time zone ({tz}). Pass --tz for the person's own")
    if a.titles:
        print("\nTitles, oldest first (PRIVATE):")
        for i in mine:
            print(i.start.date(), i.title[:110])

if __name__ == "__main__":
    main()
