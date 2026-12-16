"""A4, Chapter 3, fig:idom-opening. The ring Z[√-5] as a lattice in the plane, with the circles of norm 1, 4, 5, 6, 9.

The element a + b√-5 is the point (a, b√5), and its norm a² + 5b² is the square of its distance from 0. The program
lists the lattice points of norm at most 9 and checks which norms occur: 1, 4, 5, 6 and 9, and not 2, 3, 7 or 8. The
four factors of 6 = 2 · 3 = (1 + √-5)(1 - √-5) are marked.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style

S5 = sqrt(5)
PTS = [(a, b) for a in range(-4, 5) for b in range(-1, 2)]
NORM = {p: p[0] ** 2 + 5 * p[1] ** 2 for p in PTS}
SMALL = {p: n for p, n in NORM.items() if n <= 9}
assert sorted(set(SMALL.values())) == [0, 1, 4, 5, 6, 9]
assert sum(1 for n in SMALL.values() if n == 6) == 4 and sum(1 for n in SMALL.values() if n == 9) == 6
FACTORS = [(2, 0), (3, 0), (1, 1), (1, -1)]
assert (1 + 1 * 5) == 6 and all(NORM[p] in (4, 9, 6) for p in FACTORS)
CIRCLES = [1, 4, 5, 6, 9]

ALT = ("Dots for the numbers a + b√-5, drawn at the points (a, b√5) for a from -4 to 4 and b from -1 to 1, with the "
       "real and imaginary axes. Five circles about 0 have the squared radii 1, 4, 5, 6 and 9, and each passes "
       "through dots: ±1 on the first, ±2 on the second, ±√-5 on the third, the four points ±1 ± √-5 on the fourth, "
       "and ±3 and ±2 ± √-5 on the fifth. The points 2, 3, 1 + √-5 and 1 - √-5 are marked, the factors of 6.")


@figure("a4-idom-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.path([(-4.5, 0), (4.6, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -3.3), (0, 3.4)], color="muted", width=style.AXIS, arrow="->")
    c.label((4.6, 0), r"\mathrm{Re}", pos="below", size="footnotesize", color="muted")
    c.label((0, 3.4), r"\mathrm{Im}", pos="left", size="footnotesize", color="muted")
    for n in CIRCLES:
        c.circle((0, 0), sqrt(n), color="accent", width=style.CTRL, dash="dashed")
    for n, ang in zip(CIRCLES, [62, 58, 30, 18, 12]):
        r = sqrt(n) + 0.05
        from math import cos, radians, sin
        c.label((r * cos(radians(ang)), r * sin(radians(ang))), f"N = {n}", pos="right", size="tiny",
                color="accent", math=False, halo=True)
    for (a, b) in PTS:
        p = (a, b * S5)
        if (a, b) in FACTORS:
            c.point(p, color="ink", r=2.6)
        else:
            c.point(p, color="ink", r=1.3)
    for (a, b), name, pos in zip(FACTORS, ["2", "3", r"1+\sqrt{-5}", r"1-\sqrt{-5}"],
                                 ["below", "below", "above right", "below right"]):
        c.label((a, b * S5), name, pos=pos, size="scriptsize", halo=True)
