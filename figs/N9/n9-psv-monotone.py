"""N9, Chapter 7, fig:psv-monotone. The unit square between two discs, and the first four eigenvalues of the three sets.

For the square they are pi^2 (m^2 + n^2), for the disc of radius R the numbers (j_{m,k}/R)^2, twice for m >= 1. The
program asserts the values and that they fall when the set grows.
"""

import math

from mhb.figlib import FULL, figure


def bessel(m, x, n=64):
    return sum(math.cos(m * s - x * math.sin(s)) for s in (2 * math.pi * i / n for i in range(n))) / n


def first(m, a, b):
    up = bessel(m, b) > 0
    assert (bessel(m, a) > 0) != up
    for _ in range(50):
        c = (a + b) / 2
        a, b = (a, c) if (bessel(m, c) > 0) == up else (c, b)
    return (a + b) / 2


J = [first(0, 2, 3), first(1, 3.5, 4.5), first(1, 3.5, 4.5), first(2, 4.5, 5.5)]
SMALL = [(z / 0.5) ** 2 for z in J]
LARGE = [2 * z * z for z in J]
SQUARE = [math.pi ** 2 * s for s in (2, 5, 5, 8)]
assert [f"{v:.2f}" for v in SMALL] == ["23.13", "58.73", "58.73", "105.50"]
assert [f"{v:.2f}" for v in SQUARE] == ["19.74", "49.35", "49.35", "78.96"]
assert [f"{v:.2f}" for v in LARGE] == ["11.57", "29.36", "29.36", "52.75"]
assert all(a > b > c for a, b, c in zip(SMALL, SQUARE, LARGE))

SETS = ((SMALL, "series1", 2.0), (SQUARE, "series2", 1.0), (LARGE, "series3", 0.0))
ALT = ("(a) A square with a disc inside that touches its four sides and a disc outside through its four corners. (b) "
       "Three horizontal scales from 0 to 110, for the small disc, the square and the large disc. Each has three dots, "
       "the middle one for two equal eigenvalues. Thin lines join the dots with the same number and run to the left "
       "from the small disc to the large one.")


@figure("n9-psv-monotone", size=(FULL * 0.9, 1.75), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.aspect = "equal"
    a.circle((0, 0), math.sqrt(0.5), color="series3", width=1.1)
    a.path([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], color="series2", width=1.1, closed=True)
    a.circle((0, 0), 0.5, color="series1", width=1.1)
    for vals, col, y in SETS:
        b.path([(0, y), (113, y)], color="ink", width=0.6, arrow="->", layer=1)
        for x in (0, 50, 100):
            b.tick((x, y), (0, 1))
        for v in sorted(set(vals)):
            b.point((v, y), color=col, r=2.2)
    for x in (0, 50, 100):
        b.label((x, 0), str(x), pos="below", size="footnotesize", gap=4)
    for k in (0, 1, 3):
        b.path([(vals[k], y) for vals, _, y in SETS], color="muted", width=0.5)
    for k, name in ((0, "k=1"), (1, "k=2, 3"), (3, "k=4")):
        b.label((SMALL[k], 2), name, pos="above", size="scriptsize", gap=5)
