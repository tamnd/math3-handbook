"""A2, Chapter 10, fig:form-symplectic. The signed area form on R^2 and three symplectic bases.

B(u, v) = u_1 v_2 - u_2 v_1 is the signed area of the parallelogram on u and v. Panel (a): u = (2, 0.4) and
v = (0.6, 1.5), with B(u, v) = 2.76 > 0 because the turn from u to v is counterclockwise. Panel (b): three pairs
e, f with B(e, f) = 1, so their parallelograms all have area 1. The method: the program checks B(u, v) = 2.76,
B(v, u) = -2.76, B(e, f) = 1 for each pair, and that the matrix P taking the first pair to each other pair has
det P = 1.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint


def B(u, v):
    return u[0] * v[1] - u[1] * v[0]


u, v = (2.0, 0.4), (0.6, 1.5)
assert abs(B(u, v) - 2.76) < 1e-12 and abs(B(v, u) + 2.76) < 1e-12
PAIRS = [((1.0, 0.0), (0.0, 1.0), "ink"), ((1.0, 0.0), (1.0, 1.0), "muted"), ((1.5, 0.5), (0.4, 0.8), "accent")]
E = np.column_stack(PAIRS[0][:2])
for e, f, _ in PAIRS:
    assert abs(B(e, f) - 1) < 1e-12
    P = np.linalg.solve(E, np.column_stack([e, f]))
    assert abs(np.linalg.det(P) - 1) < 1e-12

ALT = ("Two panels. Left: two arrows u and v from the origin, a coloured parallelogram on them, and a small "
       "counterclockwise arc from u to v. Right: three parallelograms from the origin, each on a pair of arrows e "
       "and f: the unit square in black, a slanted one in grey, and a thin tilted one in colour.")


@figure("a2-form-symplectic", size=(FULL, 2.2), panels=2, alt=ALT)
def symplectic(a, b):
    a.view(-0.2, 2.8, -0.2, 2.0)
    a.polygon([(0, 0), u, (u[0] + v[0], u[1] + v[1]), v], color="accent", fill=tint("accent", 0.8), width=0.6)
    a.arrow((0, 0), u, label="u", pos="below right")
    a.arrow((0, 0), v, label="v", pos="left")
    a0, a1 = np.degrees(np.arctan2(u[1], u[0])), np.degrees(np.arctan2(v[1], v[0]))
    a.arc((0, 0), 0.45, a0, a1, color="ink", width=0.5, arrow="->")
    a.label((1.3, 0.95), "B(u, v) = 2.76", pos="center", size="small")
    a.caption = "signed area"
    b.view(-0.2, 2.3, -0.2, 1.5)
    for e, f, col in PAIRS:
        corner = (e[0] + f[0], e[1] + f[1])
        b.polygon([(0, 0), e, corner, f], color=col, width=0.5, dash="dashed")
        b.arrow((0, 0), e, color=col)
        b.arrow((0, 0), f, color=col)
    b.label((1.5, 0.5), "e", pos="right", color="accent")
    b.label((0.4, 0.8), "f", pos="above left", color="accent")
    b.caption = r"$B(e, f) = 1$"
