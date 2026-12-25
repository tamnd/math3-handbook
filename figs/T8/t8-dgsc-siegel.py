"""T8, Chapter 5, fig:dgsc-siegel. The 49 pairs (x, y) with 0 <= x, y <= 6 and the values 3x - 2y.

The program checks that all values are among the 31 integers from -12 to 18, and that (0, 0) and (2, 3) have the value 0.
"""

from mhb.figlib import figure

BOX = [(x, y) for x in range(7) for y in range(7)]
VAL = {q: 3 * q[0] - 2 * q[1] for q in BOX}
HIT = set(VAL.values())
assert len(BOX) == 49 and min(HIT) == -12 and max(HIT) == 18 and len(range(-12, 19)) == 31
assert VAL[(0, 0)] == VAL[(2, 3)] == 0
MISS = [v for v in range(-12, 19) if v not in HIT]
assert MISS == [-11, 17]

ALT = ("Left: a square grid of 49 points, with (0, 0) and (2, 3) in color and a segment between them. Right: the integers from "
       "-12 to 18 as points in four rows, with 0 in color. The points -11 and 17 are hollow, because no pair has these values.")


def place(v):
    k = v + 12
    return (0.86 * (k % 8), 4.8 - 1.3 * (k // 8))


@figure("t8-dgsc-siegel", size=(5.2, 2.6), panels=2, alt=ALT)
def plot(a, b):
    a.view(-1.1, 6.9, -1.0, 6.9)
    b.view(-0.9, 7.1, -1.0, 6.9)
    a.segment((0, 0), (2, 3), color="accent", width=1)
    for q in BOX:
        a.point(q, color="accent" if q in ((0, 0), (2, 3)) else "ink", r=2.6 if q in ((0, 0), (2, 3)) else 1.4)
    a.label((0, 0), "(0, 0)", pos="below", color="accent", size="footnotesize", gap=5)
    a.label((2, 3), "(2, 3)", pos="above left", color="accent", size="footnotesize", halo=True, gap=4)
    for v in range(-12, 19):
        q = place(v)
        b.point(q, color="accent" if v == 0 else "ink", r=2.6 if v == 0 else 1.6, hollow=v in MISS)
        b.label(q, str(v), pos="above", color="accent" if v == 0 else "ink", size="footnotesize", gap=4)
    b.label((3, 6.3), "3x - 2y", pos="center", size="footnotesize")
