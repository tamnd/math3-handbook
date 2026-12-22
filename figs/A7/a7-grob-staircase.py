"""A7, Chapter 13, fig:grob-staircase. The initial ideal (x^3, x y^2, y^4) and the eight standard monomials.

The point (a, b) is x^a y^b. The program checks the identity that gives y^4 - y^2, and counts the monomials outside
the ideal on a grid of 12 by 12.
"""

from mhb.figlib import WIDE, figure, tint

GENS = [(0, 4), (1, 2), (3, 0)]
OUT = [(a, b) for a in range(12) for b in range(12) if not any(a >= g and b >= h for g, h in GENS)]
assert sorted(OUT) == [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (2, 0), (2, 1)]
for x in range(-4, 5):
    for y in range(-4, 5):
        assert x**2 * (x * y**2 - x) - (y**2 - 1) * (x**3 - y**2) == y**4 - y**2

NAMES = {(0, 0): "1", (0, 1): "y", (0, 2): "y^2", (0, 3): "y^3", (1, 0): "x", (1, 1): "xy", (2, 0): "x^2", (2, 1): "x^2y",
         (0, 4): "y^4", (1, 2): "xy^2", (3, 0): "x^3"}
assert set(NAMES) == set(OUT) | set(GENS)
ALT = ("A grid with the exponent of x across and the exponent of y up. The shaded region lies above and to the right of a "
       "staircase with the corners y^4, xy^2 and x^3, drawn as filled dots. Below the staircase are eight hollow dots: "
       "1, y, y^2, y^3, x, xy, x^2 and x^2y.")
COL = "accent"
S = 0.62
E = 0.3
RIGHT, TOP = 4.4, 5.0


@figure("a7-grob-staircase", size=(WIDE * 0.6, 2.9), alt=ALT)
def staircase(c):
    steps = [((GENS[0][0] - E) * S, TOP * S)]
    for i, (a, b) in enumerate(GENS):
        steps.append(((a - E) * S, (b - E) * S))
        if i + 1 < len(GENS):
            steps.append(((GENS[i + 1][0] - E) * S, (b - E) * S))
    steps.append((RIGHT * S, (GENS[-1][1] - E) * S))
    c.region(steps + [(RIGHT * S, TOP * S)], color=COL, k=0.8)
    c.path(steps, color=tint(COL, 0.35), width=0.9)
    for (a, b), name in NAMES.items():
        c.point((a * S, b * S), color=COL if (a, b) in GENS else "ink", hollow=(a, b) not in GENS)
        c.label((a * S, b * S), name, pos="right", size="footnotesize", gap=4)
    c.label((3.1 * S, 3.4 * S), r"\operatorname{in}(I)", pos="center", color=COL)
