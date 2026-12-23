"""N12, Chapter 4, fig:spub-joint. Sets in the joint spectrum of -i d/dx_1 and -i d/dx_2.

(a) A disc Omega with centre (1, 0.8) and radius 0.6, its projection pi_1(Omega) = [0.4, 1.6] on the lambda_1 axis in
bold, and the strip pi_1^{-1}(pi_1(Omega)) over it, lightly shaded: Omega lies in the strip, so E(Omega) is at most
the projection of the strip, E_{P_1}(pi_1(Omega)). (b) The annulus 1 <= lambda_1^2 + lambda_2^2 <= 4. Since
-Delta = P_1^2 + P_2^2, its joint projection is E_{-Delta}([1, 4]). The program checks that sampled points of Omega
lie in the strip, and the area 3 pi of the annulus by a Riemann sum.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CX, CY, R = 1.0, 0.8, 0.6
T = np.linspace(0, 2 * math.pi, 241)
DISC = [(CX + R * math.cos(t), CY + R * math.sin(t)) for t in T[:-1]]
assert all(CX - R - 1e-12 <= x <= CX + R + 1e-12 for x, _ in DISC)
G = np.linspace(-2.5, 2.5, 2001)
XX, YY = np.meshgrid(G, G)
RR = XX * XX + YY * YY
area = float(((RR >= 1) & (RR <= 4)).sum()) * (G[1] - G[0]) ** 2
assert abs(area - 3 * math.pi) < 0.02, area
OUTER = [(2 * math.cos(t), 2 * math.sin(t)) for t in T]
INNER = [(math.cos(t), -math.sin(t)) for t in T]

ALT = ("Two square panels showing the plane with axes lambda_1 and lambda_2. Left: a small disc in the first quadrant; "
       "below it the interval from 0.4 to 1.6 on the horizontal axis is drawn thick, and a light vertical strip over "
       "that interval contains the disc. Right: a shaded annulus between the circles of radius 1 and 2 about the "
       "origin.")


@figure("n12-spub-joint", size=(FULL, 2.4), panels=2, aspect="equal", alt=ALT)
def joint(a, b):
    a.axes(-2.4, 2.4, -2.4, 2.4, xlabel=r"\lambda_1", ylabel=r"\lambda_2", xticks=[-2, -1, 1, 2],
           yticks=[-2, -1, 1, 2])
    b.axes(-2.4, 2.4, -2.4, 2.4, xlabel=r"\lambda_1", ylabel=r"\lambda_2", origin=(-2.4, -2.4),
           xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2])
    a.region([(CX - R, -2.4), (CX + R, -2.4), (CX + R, 2.4), (CX - R, 2.4)], color="accent", k=0.9)
    a.region(DISC, color="accent", k=0.6, edge="accent", width=0.8)
    a.path([(CX - R, 0), (CX + R, 0)], color="accent", width=2.2)
    a.helper((CX - R, 0), (CX - R, CY))
    a.helper((CX + R, 0), (CX + R, CY))
    a.label((CX, CY), r"\Omega", pos="center", size="footnotesize")
    b.region(OUTER + INNER, color="accent", k=0.6)
    b.circle((0, 0), 1, color="accent", width=0.8)
    b.circle((0, 0), 2, color="accent", width=0.8)
    a.caption = r"$\Omega \subseteq \pi_1^{-1}(\pi_1(\Omega))$"
    b.caption = r"$1 \le \lambda_1^2 + \lambda_2^2 \le 4$"
