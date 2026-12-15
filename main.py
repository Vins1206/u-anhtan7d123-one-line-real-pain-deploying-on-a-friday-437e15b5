"""One Line, Real Pain: Deploying on a Friday — entry for make.fun.

Candidates drafted and scored on humor first, originality second,
140-character gate:
1. "Deploying on Friday because Monday-me deserves a mystery, and
   weekend-me has already left the chat." (8/10)
2. "It's Friday: we ship now and let Monday discover which of us
   was the incident." (8/10)
3. "Friday deploy: the code is untested, the team is offline, and
   confidence is somehow at an all-time high." (7/10)
4. "We deploy on Fridays so the weekend can beta-test our regrets
   in production." (8/10)
5. "Nothing says 'happy Friday' like handing production a loaded
   merge and logging off." (9/10)
6. "Friday deploy done. If it breaks, it breaks with the whole
   weekend to think about what it did." (8/10)
Winner: candidate 5, sharpened with the 4:59 timestamp every
developer recognises.
"""
import os

LINE = (
    "Nothing says happy Friday like handing production a loaded "
    "merge at 4:59 p.m. and logging off before it lands."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
