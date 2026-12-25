"""D5, Chapter 13, fig:ldec-ball. A ball of radius e around y with three codewords, drawn in the plane.

The codewords in the ball lie at distance 1.35 from y at the angles 90, 210 and 330 degrees, and d = 2.3. The program
checks that the distance d holds for all five codewords, that d/2 < e, and that exactly three codewords are in the ball.
"""

from math import cos, dist, radians, sin

from mhb.figlib import HALF, figure

E, D = 1.5, 2.3
IN = [(1.35 * cos(radians(a)), 1.35 * sin(radians(a))) for a in (90, 210, 330)]
OUT = [(2.75 * cos(radians(a)), 2.75 * sin(radians(a))) for a in (30, 150)]
ALL = IN + OUT
assert all(dist(p, q) >= D for i, p in enumerate(ALL) for q in ALL[:i])
assert D / 2 < E and all(dist(p, (0, 0)) < E for p in IN) and all(dist(p, (0, 0)) > E for p in OUT)

ALT = ("A disc of radius e with the center y. Three codewords lie inside, near its edge, at equal angles. Each of them "
       "and two more codewords outside have a smaller circle of radius d/2, and these circles do not overlap.")


@figure("d5-ldec-ball", size=(HALF * 1.4, 2.7), aspect="equal", alt=ALT)
def draw(c):
    c.circle((0, 0), E, color="accent", width=1.2, fill="accent!12!white", layer=0)
    for p in ALL:
        c.circle(p, D / 2, color="muted", width=0.6, dash="dashed")
        c.point(p, color="ink", r=2.0)
    c.point((0, 0), color="accent", r=2.0)
    c.label((0, 0), "y", pos="below")
    c.arrow((0, 0), (E * cos(radians(20)), E * sin(radians(20))), color="accent", width=0.8)
    c.label((0.62, 0.12), "e", pos="below", color="accent")
    q = OUT[0]
    c.arrow(q, (q[0] + D / 2, q[1]), color="ink", width=0.7)
    c.label((q[0] + D / 4, q[1]), "d/2", pos="above", size="footnotesize")
