"""G13, Chapter 1, fig:lrs-glue. Two ringed spaces with isomorphic open pieces, and the glued space.

Each space is drawn as the region inside an ellipse. The program checks that the pieces U_12 and U_21 are the same region up
to the translation phi_12, and that this region is the intersection of the two images in X.
"""

import math

from mhb.figlib import WIDE, figure, tint

AX, AY, D = 1.0, 0.55, 1.25     # the half-axes, and the distance of the centres in X


def inside(p, m):
    return ((p[0] - m[0]) / AX) ** 2 + ((p[1] - m[1]) / AY) ** 2 <= 1 + 1e-9


def oval(m, n=160):
    return [(m[0] + AX * math.cos(2 * math.pi * i / n), m[1] + AY * math.sin(2 * math.pi * i / n)) for i in range(n)]


def piece(m1, m2):
    """The intersection of the ovals with the centres m1 (left) and m2 (right)."""
    t = math.acos((m2[0] - m1[0]) / 2 / AX)
    a = [(m1[0] + AX * math.cos(s), m1[1] + AY * math.sin(s)) for s in (-t + 2 * t * i / 40 for i in range(41))]
    b = [(m2[0] - AX * math.cos(s), m2[1] + AY * math.sin(s)) for s in (t - 2 * t * i / 40 for i in range(41))]
    return a + b


M1, M2 = (-1.6, 0.0), (1.6, 0.0)                    # the two separate spaces
N1, N2 = (-D / 2, -1.9), (D / 2, -1.9)              # their images in X
P12, P21, P = piece(M1, (M1[0] + D, 0)), piece((M2[0] - D, 0), M2), piece(N1, N2)
SHIFT = M2[0] - D - M1[0]
for p, q, r in zip(P12, P21, P):
    assert abs(p[0] + SHIFT - q[0]) < 1e-9 and abs(p[1] - q[1]) < 1e-9
    assert inside(r, N1) and inside(r, N2)

ALT = ("Above, two ovals X_1 and X_2 with a function a on the first and b on the second. The right end of X_1 is the shaded piece "
       "U_12, the left end of X_2 is the shaded piece U_21, and an arrow phi_12 goes from one to the other. Below, the two ovals "
       "overlap in the shaded piece and form X. Arrows psi_1 and psi_2 go down to it.")


@figure("g13-lrs-glue", size=(WIDE, 2.9), alt=ALT)
def glue(c):
    for pts in (P12, P21, P):
        c.path(pts, color=None, closed=True, fill=tint("accent", 0.72), layer=0)
    for m in (M1, M2, N1, N2):
        c.path(oval(m), color="ink", width=0.9, closed=True)
    c.label((M1[0] - AX, 0.0), "X_1", pos="left")
    c.label((M2[0] + AX, 0.0), "X_2", pos="right")
    c.label((N2[0] + AX, N2[1]), "X", pos="right")
    c.label((M1[0] - 0.35, 0), "a", pos="center", color="accent")
    c.label((M2[0] + 0.35, 0), "b", pos="center", color="accent")
    c.label((M1[0] + D / 2, 0), "U_{12}", pos="center", size="footnotesize")
    c.label((M2[0] - D / 2, 0), "U_{21}", pos="center", size="footnotesize")
    c.label((N1[0] - 0.35, N1[1]), "a", pos="center", color="accent")
    c.label((N2[0] + 0.35, N2[1]), "b", pos="center", color="accent")
    c.arrow((M1[0] + AX + 0.1, 0), (M2[0] - AX - 0.1, 0), color="ink", width=0.8)
    c.label((0, 0), r"\varphi_{12}", pos="above", gap=3)
    c.arrow((-1.45, -0.68), (-0.98, -1.28), color="ink", width=0.8)
    c.arrow((1.45, -0.68), (0.98, -1.28), color="ink", width=0.8)
    c.label((-1.22, -0.98), r"\psi_1", pos="left", gap=4)
    c.label((1.22, -0.98), r"\psi_2", pos="right", gap=4)
