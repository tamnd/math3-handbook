"""N7, Chapter 2, fig:hilb-law-fails. A norm that fails the parallelogram law, and one that satisfies it.

Left: the unit sphere |a| + |b| = 1 of the 1-norm, with e_1, e_2 and the diagonals e_1 + e_2 and e_1 - e_2 of norm 2.
The law would read 2^2 + 2^2 = 2 (1 + 1), that is 8 = 4. Right: the unit sphere a^2 + ab + b^2 = 1 of the norm of
ex:hilb-polarization-plane, an ellipse with the half axes sqrt(2/3) along (1, 1) and sqrt(2) along (1, -1). The
program checks both norms and the half axes.
"""

import math

from mhb.figlib import FULL, figure


def n1(v):
    return abs(v[0]) + abs(v[1])


def ng(v):
    a, b = v
    return math.sqrt(a * a + a * b + b * b)


E1, E2 = (1, 0), (0, 1)
assert n1(E1) == n1(E2) == 1 and n1((1, 1)) == n1((1, -1)) == 2
assert n1((1, 1)) ** 2 + n1((1, -1)) ** 2 == 8 != 2 * (n1(E1) ** 2 + n1(E2) ** 2)
H1, H2 = math.sqrt(2 / 3), math.sqrt(2)          # the half axes along (1, 1) and (1, -1)
assert abs(ng((H1 / math.sqrt(2), H1 / math.sqrt(2))) - 1) < 1e-14
assert abs(ng((H2 / math.sqrt(2), -H2 / math.sqrt(2))) - 1) < 1e-14
for k in range(8):                                # the parallelogram law holds for this norm
    u, v = (math.cos(k), math.sin(2 * k)), (math.sin(k + 1), 0.3 * k)
    s, d = (u[0] + v[0], u[1] + v[1]), (u[0] - v[0], u[1] - v[1])
    assert abs(ng(s) ** 2 + ng(d) ** 2 - 2 * (ng(u) ** 2 + ng(v) ** 2)) < 1e-12


def ellipse(t):
    c, s = math.cos(t), math.sin(t)
    a, b = H1 * c / math.sqrt(2) + H2 * s / math.sqrt(2), H1 * c / math.sqrt(2) - H2 * s / math.sqrt(2)
    return (a, b)


ALT = ("Two panels. Left: the unit sphere of the 1-norm, a square standing on a corner with corners at (1, 0), (0, 1), "
       "(-1, 0) and (0, -1), with the arrows e_1 and e_2 to two corners and the dashed arrows e_1 + e_2 and e_1 - e_2 "
       "to the points (1, 1) and (1, -1), outside the square. Right: the unit sphere of the norm (a^2 + ab + b^2)^(1/2), "
       "an ellipse with its long axis along the line b = -a and its short axis along the line b = a.")


@figure("n7-hilb-law-fails", size=(FULL * 0.9, 2.1), panels=2, alt=ALT)
def law_fails(left, right):
    left.axes(-1.25, 1.35, -1.25, 1.25, xlabel="a", ylabel="b", xticks=[], yticks=[], over=0.12, zero="")
    left.region([(1, 0), (0, 1), (-1, 0), (0, -1)], color="accent", k=0.85, edge="accent")
    left.arrow((0, 0), (1, 0), color="ink", width=1.0)
    left.arrow((0, 0), (0, 1), color="ink", width=1.0)
    left.arrow((0, 0), (1, 1), color="accent", width=0.9, dash="dashed")
    left.arrow((0, 0), (1, -1), color="accent", width=0.9, dash="dashed")
    left.label((1, 0), "e_1", pos="below", size="footnotesize", gap=3)
    left.label((0, 1), "e_2", pos="left", size="footnotesize", gap=3)
    left.label((1, 1), "e_1 + e_2", pos="above", color="accent", size="footnotesize", gap=2)
    left.label((1, -1), "e_1 - e_2", pos="below", color="accent", size="footnotesize", gap=2)
    left.caption = r"$\lVert \cdot \rVert_1$"
    right.axes(-1.25, 1.35, -1.25, 1.25, xlabel="a", ylabel="b", xticks=[], yticks=[], over=0.12, zero="")
    pts = [ellipse(2 * math.pi * i / 240) for i in range(240)]
    right.region(pts, color="accent", k=0.85, edge="accent")
    right.segment((-0.9, -0.9), (0.9, 0.9), color="muted", width=0.4, dash="dotted")
    right.segment((-1.1, 1.1), (1.1, -1.1), color="muted", width=0.4, dash="dotted")
    right.label((1, -1), "b = -a", pos="below right", size="scriptsize", color="muted", gap=0)
    right.caption = r"$a^2 + ab + b^2 = 1$"
