"""S20, Chapter 1, fig:npt-triangles (01-npt-lists.md).

The triangle numbers as dot patterns: pattern n has rows of 1, 2, ..., n dots. The program asserts the counts
1, 3, 6, 10, 15 and draws the five patterns with their counts below.
"""
from mhb.figlib import FULL, figure

S = 0.62                      # the distance between neighbouring dots
pats, x0 = [], 0.0
for n in range(1, 6):
    dots = [(x0 + (c - r / 2) * S + (n - 1) * S / 2, (n - 1 - r) * S * 0.87) for r in range(n) for c in range(r + 1)]
    pats.append((x0 + (n - 1) * S / 2, dots))
    x0 += (n - 1) * S + 1.2
assert [len(d) for _, d in pats] == [1, 3, 6, 10, 15]


@figure("s20-npt-triangles", size=(FULL * 0.8, 1.35), alt="Five triangles of dots. They have 1, 3, 6, 10 and 15 dots. Each triangle has one more row than the one before it, and the new row is one dot longer than the old bottom row.")
def triangles(c):
    for i, (cx, dots) in enumerate(pats):
        for p in dots:
            c.point(p, color="accent", r=2.4)
        c.label((cx, -0.6), str(len(dots)), pos="center", size="footnotesize")
