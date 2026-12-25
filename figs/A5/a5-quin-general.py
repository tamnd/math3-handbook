"""A5, Chapter 9, fig:quin-general. The general cubic: F = K(t_1, t_2, t_3) over E = K(e_1, e_2, e_3).

Left: the two fields, with the degree 3! = 6 on the edge. Right: t_1, t_2, t_3 as the vertices of a triangle; the
rotation (1 2 3) and the reflection (1 2) generate the six permutations. The program checks at three rational points that the
six permutations of the t_i fix e_1, e_2, e_3, that (1 2 3) and (1 2) generate a group of order 6, and that the
discriminant (t_1 - t_2)^2 (t_1 - t_3)^2 (t_2 - t_3)^2 agrees there with its formula in the e_i.
"""

import itertools
import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def elem(t):
    return (t[0] + t[1] + t[2], t[0] * t[1] + t[0] * t[2] + t[1] * t[2], t[0] * t[1] * t[2])


POINTS = [(Fraction(2), Fraction(-3), Fraction(5)), (Fraction(1, 2), Fraction(7), Fraction(-4, 3)),
          (Fraction(0), Fraction(11), Fraction(13))]
for t in POINTS:
    for p in itertools.permutations(range(3)):
        assert elem([t[p[i]] for i in range(3)]) == elem(t)
    s1, s2, s3 = elem(t)
    disc = ((t[0] - t[1]) * (t[0] - t[2]) * (t[1] - t[2])) ** 2
    assert disc == s1 ** 2 * s2 ** 2 - 4 * s2 ** 3 - 4 * s1 ** 3 * s3 + 18 * s1 * s2 * s3 - 27 * s3 ** 2


def compose(p, q):  # p after q
    return tuple(p[q[i]] for i in range(3))


GROUP = {(0, 1, 2)}
GENS = [(1, 2, 0), (1, 0, 2)]
while True:
    new = {compose(g, h) for g in GENS for h in GROUP} | GROUP
    if new == GROUP:
        break
    GROUP = new
assert len(GROUP) == 6

V = [(math.cos(math.pi / 2 + 2 * math.pi * k / 3), math.sin(math.pi / 2 + 2 * math.pi * k / 3)) for k in range(3)]
ALT = ("Two panels. Left: two fields one above the other, F equal to K of t 1, t 2, t 3 at the top and E equal to K "
       "of e 1, e 2, e 3 at the bottom, joined by an edge labelled 6. Right: a triangle with vertices t 1 at the "
       "top, t 2 at the lower left and t 3 at the lower right. A curved arrow round the centre shows the rotation 1 "
       "2 3, and a double arrow beside the left edge from t 1 to t 2 shows the swap 1 2. Below the lower edge stands "
       "e 1, e 2, e 3 fixed.")


@figure("a5-quin-general", size=(FULL, 2.2), panels=2, share=False, ratios=(0.8, 1), alt=ALT)
def general(a, b):
    a.view(-1.6, 1.6, -0.4, 2.4)
    a.label((0, 2.0), r"F = K(t_1, t_2, t_3)", pos="center", color="accent")
    a.label((0, 0.0), r"E = K(e_1, e_2, e_3)", pos="center")
    a.segment((0, 0.3), (0, 1.7), color="muted", width=0.6)
    a.label((0, 1.0), r"3! = 6", pos="right", size="footnotesize", color="muted")
    a.caption = "the fields"

    b.view(-1.8, 1.8, -1.0, 1.5)
    b.polygon(V + [V[0]], color="muted", width=0.6)
    names = [r"t_1", r"t_2", r"t_3"]
    pos = ["above", "below left", "below right"]
    for p, nm, q in zip(V, names, pos):
        b.point(p, nm, pos=q, color="accent", r=2.4, lcolor="ink")
    arc = [(0.42 * math.cos(u), 0.42 * math.sin(u)) for u in [math.pi * (0.2 + 1.3 * i / 40) for i in range(41)]]
    b.path(arc, color="ink", width=0.6, arrow="->")
    b.label((0.0, 0.0), r"(1\ 2\ 3)", pos="center", size="scriptsize")
    nx, ny = -math.sqrt(3) / 2 * 0.22, 0.5 * 0.22
    p0 = (V[0][0] + 0.15 * (V[1][0] - V[0][0]) + nx, V[0][1] + 0.15 * (V[1][1] - V[0][1]) + ny)
    p1 = (V[1][0] + 0.15 * (V[0][0] - V[1][0]) + nx, V[1][1] + 0.15 * (V[0][1] - V[1][1]) + ny)
    b.arrow(p0, p1, color="ink", both=True, width=0.6)
    b.label(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), r"(1\ 2)", pos="above left", size="scriptsize")
    b.label((0, -0.78), r"e_1, e_2, e_3", pos="left", size="footnotesize", color="muted", gap=1)
    b.text((0, -0.78), " fixed", pos="right", size="footnotesize", color="muted", gap=1)
    b.caption = r"$S_3$ permutes $t_1, t_2, t_3$"
