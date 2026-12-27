"""F2, Chapter 10, fig:pa-presburger-sets. Subsets of N drawn on 0..29. The sets that a formula of L_+ defines are
eventually periodic: the evens, the numbers with remainder 1 or 2 mod 5, and a finite set together with all numbers
from 20 on. The squares are not eventually periodic, so no formula of L_+ defines them.

The program builds the rows from their definitions and checks that the first three rows are eventually periodic on
the drawn range and that the squares row is not, with gaps that grow.
"""

from mhb.figlib import FULL, figure

N = 30
ROWS = [
    ("evens", [n % 2 == 0 for n in range(N)], True),
    ("1 or 2 mod 5", [n % 5 in (1, 2) for n in range(N)], True),
    ("finite, then all", [n in (1, 4, 6, 11) or n >= 20 for n in range(N)], True),
    ("squares", [int(n ** 0.5) ** 2 == n for n in range(N)], False),
]


def periodic_from(row, start, p):
    return all(row[n] == row[n + p] for n in range(start, len(row) - p))


assert periodic_from(ROWS[0][1], 0, 2) and periodic_from(ROWS[1][1], 0, 5) and periodic_from(ROWS[2][1], 20, 1)
sq = [n for n in range(N) if ROWS[3][1][n]]
assert sq == [0, 1, 4, 9, 16, 25]
assert all(b - a < d - c for (a, b), (c, d) in zip(zip(sq, sq[1:]), zip(sq[1:], sq[2:])))

ALT = ("A grid of four rows of 30 small squares, for the numbers 0 to 29, with a filled square for each member. Row "
       "1: the even numbers. Row 2: the numbers with remainder 1 or 2 when divided by 5. Row 3: the numbers 1, 4, 6, "
       "11 and every number from 20 on. These three sets are definable. Row 4, in dark grey: the squares 0, 1, 4, 9, "
       "16, 25, with gaps that grow; this set is not definable.")

H_IN = 1.35


@figure("f2-pa-presburger-sets", size=(FULL, H_IN), alt=ALT)
def presburger_sets(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, s = 2.6, 0.3
    for i, (name, row, ok) in enumerate(ROWS):
        y = H - 0.45 - 0.62 * i
        c.text((x0 - 0.15, y + s / 2), name, pos="left", size="scriptsize", color="ink" if ok else "accent")
        for n, v in enumerate(row):
            x = x0 + n * (s + 0.035)
            pts = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
            if v:
                c.region(pts, color="accent" if ok else "ink", k=0.25 if ok else 0.2, edge="muted")
            else:
                c.path(pts, color="light", width=0.4, closed=True)
    for n in (0, 10, 20, 29):
        c.label((x0 + n * (s + 0.035) + s / 2, H - 0.45 - 0.62 * 3), rf"{n}", pos="below", size="scriptsize",
                color="muted")
