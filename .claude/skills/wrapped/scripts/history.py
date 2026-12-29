"""Private git stats for a project's story: counts and commit titles. Never publish the output.

history.py <range> [skip-folder ...] [--by <name>]     range: 2026, 2025-06..2026-03, 2024..2026, or 2025-06.. up to today

Counts everyone's commits. --by keeps only those one person or tool wrote or co-wrote, such as --by claude.
"""
import argparse, datetime, pathlib, re, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from summary import DAY, parse_range, summarize

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace", check=True).stdout

def worked_on(name, row):
    """Did this person or tool write the commit, or get credited in its message?"""
    who = rf"(?<!\w){re.escape(name)}(?!\w)"
    return re.search(who, row[1], re.I) or re.search(rf"(co-authored-by:|generated with)[^\n]*{who}", row[3], re.I)

def commits(*rng):
    raw = git("log", "--no-merges", "--format=%aI%x1f%aN%x1f%s%x1f%b%x1e", *rng)
    return [r.strip("\n").split("\x1f") for r in raw.split("\x1e") if r.strip()]

def day(row):
    return datetime.date.fromisoformat(row[0][:10])

def stats(span, skip=(), by=None):
    first, last = parse_range(span)
    oldest = min((r[0] for r in commits()), default="9999")
    if git("rev-parse", "--is-shallow-repository").strip() == "true" and oldest[:10] > str(first):
        print(f"WARNING: shallow clone, counts may be low. Run: git fetch --filter=blob:none --shallow-since={first - DAY} origin <default-branch>\n")
    paths = ["--", ":/", *(f":(top,exclude){folder}" for folder in skip)] if skip else []
    rows = [r for r in commits(*paths) if first <= day(r) <= last]
    kept = [r for r in rows if worked_on(by, r)] if by else rows
    if not kept:
        sys.exit(f"No commits found in {span}" + (f" by {by}, out of {len(rows)}" if by else ""))
    if by:
        print(f"Commits by or with {by}: {len(kept)} of {len(rows)} ({100*len(kept)//len(rows)}%)")
    else:
        bots = [r for r in kept if r[1].endswith("[bot]")]
        print(f"Commits: {len(kept)}, from {len({r[1] for r in kept})} author names" + (f". From bots: {len(bots)}" if bots else ""))
    dates = [datetime.datetime.fromisoformat(r[0]) for r in kept]
    summarize(dates, dates, first, last)
    print("\nCommit titles, oldest first (for finding themes):")
    for r in reversed(kept):
        print(r[0][:10], r[2][:110])

if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1][:1].isdigit():
        sys.exit(__doc__)
    p = argparse.ArgumentParser(usage=__doc__)
    p.add_argument("range"); p.add_argument("skip", nargs="*"); p.add_argument("--by")
    a = p.parse_intermixed_args()
    stats(a.range, a.skip, a.by)
