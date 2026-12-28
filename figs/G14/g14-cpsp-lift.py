"""G14, Chapter 3, fig:cpsp-lift. The isomorphism on a hyperplane and its lift to the whole space.

The program checks in one small case that the restriction is onto: on the projective plane with E = O the forms of degree
m map onto the forms of degree m in two variables.
"""

from mhb.figlib import figure

for m in range(6):
    plane = {(a, b, m - a - b) for a in range(m + 1) for b in range(m + 1 - a)}
    line = {(a, m - a) for a in range(m + 1)}
    assert {(a, b) for a, b, e in plane if e == 0} == line

ALT = ("A large frame marked P^n with a flat parallelogram marked H in its lower part. On H an arrow marked phi_H goes "
       "from F restricted to H to E restricted to H. Above it a dashed arrow marked phi goes from F to E. Two vertical "
       "arrows go from F and from E down to their restrictions.")


@figure("g14-cpsp-lift", size=(4.4, 2.6), alt=ALT)
def lift(c):
    c.rounded_rect(-1.4, -1.35, 7.4, 3.75, 0.35, color="muted", width=0.8)
    c.label((-1.2, 3.65), r"\mathbb{P}^n", pos="below right")
    c.region([(-1.0, -1.05), (5.8, -1.05), (7.0, 0.95), (0.2, 0.95)], color="accent", k=0.86, edge="accent", width=0.7)
    c.label((6.2, 0.9), "H", pos="below", color="accent")
    top, low, left, right = 2.7, 0.0, 1.2, 4.8
    for x, name in ((left, r"\mathcal{F}"), (right, r"\mathcal{E}")):
        c.label((x, top), name, pos="center")
        c.label((x, low), name + r"|_H", pos="center")
        c.arrow((x, top - 0.45), (x, low + 0.45), color="muted", width=0.8)
    c.arrow((left + 0.45, top), (right - 0.45, top), color="ink", width=1.2, dash="dashed")
    c.label(((left + right) / 2, top), r"\varphi", pos="above")
    c.arrow((left + 0.7, low), (right - 0.7, low), color="ink", width=1.2)
    c.label(((left + right) / 2, low), r"\varphi_H", pos="above")
    c.label(((left + right) / 2, low), r"\cong", pos="below", size="small")
