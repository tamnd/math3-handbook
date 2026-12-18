"""C4, Chapter 3, fig:kkt-gradient-cone. The cone of the active gradients at the corner (2, 1) of the opening region.

The region is x^2 + y^2 <= 5 and y <= 1, with g_1 = x^2 + y^2 - 5 and g_2 = y - 1, and f = -x - 2y. At (2, 1) the
active gradients are (4, 2) and (0, 1), and -grad f = (1, 2) = (1/4)(4, 2) + (3/2)(0, 1). The program checks this
sum, checks that the weights are positive, and checks that the corner lies on both boundaries."""

import math

from mhb.figlib import WIDE, figure

P = (2.0, 1.0)
G1, G2, MF = (4.0, 2.0), (0.0, 1.0), (1.0, 2.0)
L1, L2 = 0.25, 1.5
assert P[0] ** 2 + P[1] ** 2 == 5 and P[1] == 1
assert (2 * P[0], 2 * P[1]) == G1
assert L1 > 0 and L2 > 0 and (L1 * G1[0] + L2 * G2[0], L1 * G1[1] + L2 * G2[1]) == MF
R = math.sqrt(5)
A0 = math.degrees(math.asin(1 / R))
Y0 = -0.6
A1 = math.degrees(math.asin(Y0 / R))
N = 60
ARC = [(R * math.cos(math.radians(A0 + (A1 - A0) * k / N)), R * math.sin(math.radians(A0 + (A1 - A0) * k / N)))
       for k in range(N + 1)]
REGION = [(0.4, 1.0)] + ARC + [(0.4, Y0)]
RHO = 2.6
B0, B1 = math.degrees(math.atan2(G1[1], G1[0])), 90.0
WEDGE = [P] + [(P[0] + RHO * math.cos(math.radians(B0 + (B1 - B0) * k / N)),
                P[1] + RHO * math.sin(math.radians(B0 + (B1 - B0) * k / N))) for k in range(N + 1)]
U = (P[0] + L1 * G1[0], P[1] + L1 * G1[1])
V = (P[0] + L2 * G2[0], P[1] + L2 * G2[1])
W = (P[0] + MF[0], P[1] + MF[1])

ALT = ("Near the corner (2, 1) of the opening region, which is tinted grey below the line y = 1 and inside the circle. "
       "From the corner, a tinted wedge opens upward and to the right, between the directions (2, 1) and (0, 1). Two "
       "arrows along its edges are a quarter of the gradient (4, 2) and three halves of the gradient (0, 1). The "
       "accent arrow minus the gradient of f points to (3, 3), inside the wedge, and dashed lines complete the "
       "parallelogram of the two edge arrows.")


@figure("c4-kkt-gradient-cone", size=(WIDE, 2.8), alt=ALT)
def gradient_cone(c):
    c.view(0.3, 5.0, -0.7, 3.9)
    c.region(REGION, color="muted", k=0.8)
    c.polyline(ARC, color="ink")
    c.segment((0.4, 1.0), P, color="ink")
    c.region(WEDGE, color="accent", k=0.8)
    c.segment(U, W, color="muted", width=0.5, dash="dashed")
    c.segment(V, W, color="muted", width=0.5, dash="dashed")
    c.arrow(P, U, label="\\tfrac14 \\nabla g_1", pos="below right")
    c.arrow(P, V, label="\\tfrac32 \\nabla g_2", pos="left")
    c.arrow(P, W, color="accent", label="-\\nabla f", pos="right")
    c.point(P, label="(2, 1)", pos="below left")
    c.label((1.2, 0.2), "S")
