"""G1, Chapter 5, fig:tcpt-opening. A cover of [0, 1] with a finite subcover, and a cover of (0, 1] with none.

Top: the open intervals (x - R, x + R) for x = 0, 0.05, ..., 1 cover [0, 1]; the five with x = 0, 0.25, ..., 1 form a
finite subcover, drawn in the accent colour. Bottom: the intervals (1/n, 2) for n = 1, ..., N cover the points of
(0, 1] down to 1/N, and the cover by all of them has no finite subcover: the intervals with n <= m miss 1/(2m). The
program checks both facts on a fine grid. The x-axis is stretched by SX.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

SX, R, N = 4.0, 0.15, 14
CENTRES = [k / 20 for k in range(21)]
SUB = [0.0, 0.25, 0.5, 0.75, 1.0]
GRID = [k / 1000 for k in range(1001)]
assert all(any(abs(t - x) < R for x in SUB) for t in GRID)
for m in range(1, 60):
    t = Fraction(1, 2 * m)
    assert all(not (Fraction(1, n) < t) for n in range(1, m + 1))
ALT = ("Two rows. Top row: a number line from 0 to 1 with many short overlapping open intervals stacked above it; "
       "five of them, in colour, already cover the whole line segment. Bottom row: a number line from 0 to 1 with "
       "intervals starting at 1, 1/2, 1/3 and so on and running off to the right; their left ends crowd towards 0, "
       "which is drawn as a hollow dot.")


@figure("g1-tcpt-opening", size=(FULL * 0.9, 2.3), alt=ALT)
def opening(c):
    c.view(-0.25 * SX, 1.25 * SX, -1.6, 1.0)
    y0 = 0.0
    c.segment((0, y0), (SX, y0), color="ink", width=1.2)
    for x in (0, 1):
        c.point((SX * x, y0), r=1.6)
        c.label((SX * x, y0), str(x), pos="below", size="footnotesize", gap=3)
    for k, x in enumerate(CENTRES):
        if x in SUB:
            continue
        h = y0 + 0.12 + 0.07 * (k % 6)
        c.segment((SX * (x - R), h), (SX * (x + R), h), color="light", width=0.8)
    for k, x in enumerate(SUB):
        h = y0 + 0.62 + 0.1 * (k % 2)
        c.segment((SX * (x - R), h), (SX * (x + R), h), color="accent", width=1.2)
    y1 = -1.2
    c.segment((0, y1), (SX, y1), color="ink", width=1.2)
    c.point((0, y1), r=1.6, hollow=True)
    c.point((SX, y1), r=1.6)
    c.label((0, y1), "0", pos="below", size="footnotesize", gap=3)
    c.label((SX, y1), "1", pos="below", size="footnotesize", gap=3)
    for n in range(1, N + 1):
        h = y1 + 0.15 + 0.8 * (n - 1) / N
        c.segment((SX / n, h), (1.22 * SX, h), color="accent" if n <= 3 else "muted", width=0.8)
    for n in (2, 3, 4):
        c.segment((SX / n, y1 - 0.05), (SX / n, y1 + 0.05), color="ink", width=0.5)
        c.label((SX / n, y1), r"\tfrac{1}{%d}" % n, pos="below", size="scriptsize", gap=3)
