"""Shared by history.py and activity.py: read a time range, and turn dates into the counts a story needs."""
import calendar, collections, datetime, re, sys

DAY = datetime.timedelta(days=1)

def edge(text, last):
    """'2026', '2026-03' or '2026-03-14' as its first or last day."""
    m = re.fullmatch(r"(\d{4})(?:-(\d\d?))?(?:-(\d\d?))?", text.strip())
    if not m:
        sys.exit(f"I can't read \"{text}\" as a date. Use 2026, 2026-03 or 2026-03-14, or a range like 2025-06..2026-03")
    y, mo, d = (int(v) if v else None for v in m.groups())
    try:
        if d:
            return datetime.date(y, mo, d)
        if mo:
            return datetime.date(y, mo, calendar.monthrange(y, mo)[1] if last else 1)
        return datetime.date(y, 12 if last else 1, 31 if last else 1)
    except ValueError:
        sys.exit(f"\"{text}\" isn't a real date")

def parse_range(text):
    """First and last day, both included. '2026', '2024..2026', '2026-02-10..2026-06', or '2025-06..' up to today."""
    start, dots, end = text.partition("..")
    first = edge(start, False)
    last = edge(end, True) if end else datetime.date.today() if dots else edge(start, True)
    if (last - first).days < 11:
        sys.exit("The range must cover at least 12 days")
    return first, last

def slices(first, last):
    """The first day of each of 12 parts: calendar months for a full year, otherwise 12 equal parts."""
    if (first.month, first.day, last.month, last.day) == (1, 1, 12, 31) and first.year == last.year:
        return [datetime.date(first.year, m, 1) for m in range(1, 13)]
    total = (last - first).days + 1
    return [first + DAY * (total * i // 12) for i in range(12)]

def summarize(starts, active, first, last):
    """starts: when each commit, chat or event happened. active: every moment that makes a day count."""
    begins = slices(first, last)
    size = collections.Counter(sum(b <= d.date() for b in begins) - 1 for d in starts)
    top = max(size.values())
    days = sorted({d.date() for d in active if first <= d.date() <= last})
    best = run = 1
    for a, b in zip(days, days[1:]):
        run = run + 1 if (b - a).days == 1 else 1
        best = max(best, run)
    months = collections.Counter((d.year, d.month) for d in starts)
    (y, m), n = months.most_common(1)[0]
    print(f"Range: {first} to {last}")
    print(f"Active days: {len(days)}, longest streak: {best}")
    print(f"Busiest month: {calendar.month_name[m]} {y} ({n})")
    print("Shape of the year, 12 parts, 0-9:", [max(1, round(9 * size[i] / top)) if size[i] else 0 for i in range(12)])
    if begins[1].day != 1:
        print("Parts start on:", ", ".join(map(str, begins)))
