"""D14, Chapter 11, fig:pcpg-walk. A walk with 7 steps, and the two opinions that the constraint of one step compares."""

import math

from mhb.figlib import FULL, figure

T, I = 7, 4
P = [(1.0 + 1.75 * k, 1.35 + 0.28 * math.sin(2.1 * k)) for k in range(T + 1)]
assert len(P) == T + 1 and I - 1 == 3

ALT = ("Eight points v0 to v7 in a row from left to right, joined by seven lines, the steps of a walk. The line from v3 to v4 is heavy and coloured. "
       "A dashed arrow goes in a bow above the row from v0 to v3, with the label opinion of v0 on v3. Another dashed arrow goes in a bow above the row from v7 to v4, with the label opinion of v7 on v4. "
       "Below the heavy line stands the pair that the constraint of this edge must accept: the value at v3 of the letter a of v0, and the value at v4 of the letter a prime of v7.")


def bow(p, q, h, n=40):
    return [((1 - s) * p[0] + s * q[0], (1 - s) * p[1] + s * q[1] + 4 * h * s * (1 - s)) for s in (k / n for k in range(n + 1))]


@figure("d14-pcpg-walk", size=(FULL, 1.6), alt=ALT)
def draw(c):
    for k in range(T):
        hot = k == I - 1
        c.segment(P[k], P[k + 1], width=2.4 if hot else 1.0, color="accent" if hot else "ink")
    for a, b in ((0, I - 1), (T, I)):
        q = (P[b][0] + (-0.08 if a == 0 else 0.08), P[b][1] + 0.16)
        pts = bow((P[a][0], P[a][1] + 0.12), q, 1.1)
        c.polyline(pts, width=1.0, dash="dashed", arrow="->")
        c.label(((P[a][0] + P[b][0]) / 2, 3.2), rf"\text{{opinion of }} v_{a} \text{{ on }} v_{b}", pos="center", size="footnotesize")
    for k, p in enumerate(P):
        c.point(p, r=2.6 if k in (0, I - 1, I, T) else 2.0)
        c.label((p[0], p[1] - 0.12), rf"v_{k}", pos="below", size="small")
    m = ((P[I - 1][0] + P[I][0]) / 2, 0.15)
    c.label(m, r"(a(v_3), \, a'(v_4)) \in C_{e_4} \, ?", pos="center", size="small", color="accent")
    c.view(0.5, 13.8, -0.2, 3.45)
