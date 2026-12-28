"""Private git stats for a project's story: counts and commit titles. Never publish the output.

history.py <range> [skip-folder ...]     range: 2026, 2025-06..2026-03, 2024..2026, or 2025-06.. up to today
"""
import datetime, pathlib, re, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from summary import DAY, parse_range, summarize

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout

def is_claude(author, body):
    return author.lower().startswith("claude") or re.search(r"co-authored-by:\s*claude|generated with \[?claude", body, re.I)

def commits(*rng):
    raw = git("log", "--no-merges", "--format=%aI%x1f%an%x1f%s%x1f%b%x1e", *rng)
    return [r.strip("\n").split("\x1f") for r in raw.split("\x1e") if r.strip()]

def day(row):
    return datetime.date.fromisoformat(row[0][:10])

def stats(span, skip=()):
    first, last = parse_range(span)
    oldest = min((r[0] for r in commits()), default="9999")
    if git("rev-parse", "--is-shallow-repository").strip() == "true" and oldest[:10] > str(first):
        print(f"WARNING: shallow clone, counts may be low. Run: git fetch --filter=blob:none --shallow-since={first - DAY} origin <default-branch>\n")
    paths = ["--", ":/", *(f":(top,exclude){folder}" for folder in skip)] if skip else []
    rows = [r for r in commits(*paths) if first <= day(r) <= last]
    mine = [r for r in rows if is_claude(r[1], r[3])]
    if not mine:
        sys.exit(f"No Claude commits found in {span}")
    print(f"Claude commits: {len(mine)} of {len(rows)} ({100*len(mine)//len(rows)}%)")
    dates = [datetime.datetime.fromisoformat(r[0]) for r in mine]
    summarize(dates, dates, first, last)
    print("\nCommit titles, oldest first (for finding themes):")
    for r in reversed(mine):
        print(r[0][:10], r[2][:110])

if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1][0].isdigit():
        sys.exit(__doc__)
    stats(sys.argv[1], sys.argv[2:])
