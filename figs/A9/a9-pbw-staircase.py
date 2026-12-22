"""A9, Chapter 10, fig:pbw-staircase. The monomials f^a h^b e^c with a + b + c <= 3 as lattice points in four layers.

The program checks that the layers b = 0, 1, 2, 3 hold 10, 6, 3 and 1 points, 20 in all.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

LAYER = [[(a, d) for a in range(4) for d in range(4) if a + b + d <= 3] for b in range(4)]
assert [len(p) for p in LAYER] == [10, 6, 3, 1] and sum(map(len, LAYER)) == comb(6, 3) == 20

ALT = ("Four panels for b = 0, 1, 2, 3. In each panel the points (a, c) with a + b + c at most 3 form a triangle. The "
       "triangles have 10, 6, 3 and 1 points. The corners are named: 1, f^3 and e^3 in the first panel, h, h^2 and h^3 "
       "at the origins of the others.")

S = 0.3


@figure("a9-pbw-staircase", size=(FULL, 1.85), alt=ALT)
def staircase(c):
    for b, pts in enumerate(LAYER):
        x0 = 1.36 * b
        n = 3 - b
        if n:
            c.polygon([(x0, 0), (x0 + n * S, 0), (x0, n * S)], fill=tint("accent", 0.88), color="accent", width=0.4)
        c.arrow((x0, 0), (x0 + 1.05, 0), color="muted", width=0.5)
        c.arrow((x0, 0), (x0, 1.1), color="muted", width=0.5)
        c.label((x0 + 1.05, 0), "a", pos="above", size="footnotesize", color="muted")
        c.label((x0, 1.1), "c", pos="right", size="footnotesize", color="muted")
        for a, d in pts:
            c.point((x0 + a * S, d * S), color="accent")
        c.label((x0 + 0.45, -0.3), f"b = {b}", pos="below", size="footnotesize")
        name = ["1", "h", "h^2", "h^3"][b]
        c.label((x0, -0.02), name, pos="below", size="footnotesize")
    c.label((3 * S, -0.02), "f^3", pos="below", size="footnotesize")
    c.label((0.02, 3 * S), "e^3", pos="right", size="footnotesize")
