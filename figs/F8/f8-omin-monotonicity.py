"""F8 Chapter 13, fig:omin-monotonicity. A semialgebraic function on (-3, 3) with the cuts -1, 1, 2.

f = sqrt(x + 3) on (-3, -1), f = 1 + (1 - x)^2/2 on [-1, 1], f = 1 on (1, 2], f = 8/5 + (x - 2)^2 on (2, 3).
The program checks on a grid that f is increasing, decreasing, constant and increasing on the four pieces.
"""

import math

from mhb.figlib import FULL, figure

PIECES = [(-3, -1, lambda x: math.sqrt(x + 3)), (-1, 1, lambda x: 1 + (1 - x) ** 2 / 2), (1, 2, lambda x: 1.0),
          (2, 3, lambda x: 1.6 + (x - 2) ** 2)]
WAY = []
for a, b, f in PIECES:
    v = [f(a + (b - a) * k / 200) for k in range(1, 200)]
    d = {(q > p) - (q < p) for p, q in zip(v, v[1:])}
    assert len(d) == 1
    WAY.append(d.pop())
assert WAY == [1, -1, 0, 1]
assert PIECES[0][2](-1) != PIECES[1][2](-1) and PIECES[1][2](1) == PIECES[2][2](1) != PIECES[3][2](2)

ALT = ("The graph of a function over the interval from -3 to 3 with dotted vertical lines at -1, 1 and 2. It rises "
       "up to -1, jumps up, falls to 1, is constant up to 2, jumps up and rises again. Full dots and empty circles "
       "show the values at the jumps.")


@figure("f8-omin-monotonicity", size=(FULL * 0.72, 2.2), aspect="auto", alt=ALT)
def monotonicity(c):
    for x in (-1, 1, 2):
        c.segment((x, 0), (x, 3.3), color="muted", width=0.5, dash="dotted")
    c.arrow((-3.3, 0), (3.5, 0), width=0.5)
    c.label((3.5, 0), "x", pos="right", size="footnotesize", gap=3)
    for x in (-3, -1, 1, 2, 3):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=5)
    for a, b, f in PIECES:
        c.function(f, a, b, n=80, color="accent", width=1.5)
    c.point((-3, 0), r=2.2, hollow=True, color="accent")
    c.point((-1, math.sqrt(2)), r=2.2, hollow=True, color="accent")
    c.point((-1, 3), r=2.2, color="accent")
    c.point((1, 1), r=2.2, color="accent")
    c.point((2, 1), r=2.2, color="accent")
    c.point((2, 1.6), r=2.2, hollow=True, color="accent")
    c.point((3, 2.6), r=2.2, hollow=True, color="accent")
