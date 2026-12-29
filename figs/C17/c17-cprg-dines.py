"""C17, Chapter 8, fig:cprg-dines. The joint image of two quadratic forms on R^2.

(a) q(x) = (x^T A x, x^T B x) with A = [[2, 0], [0, 1]] and B = [[0, 1], [1, 1/2]]. On the unit circle
q(cos t, sin t) = (3/2 + cos(2t)/2, 1/4 - cos(2t)/4 + sin(2t)), an ellipse E, and the image W is the cone over E.
(b) q(x) = (x1^2, 2 x1 x2). The image of the circle is the ellipse (1/2 + cos(2t)/2, sin(2t)), which passes
through 0, and W is the open half-plane u > 0 together with the origin.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2.0, 0.0], [0.0, 1.0]])
B = np.array([[0.0, 1.0], [1.0, 0.5]])
TS = np.linspace(0, 2 * math.pi, 241)[:-1]


def image(a, b, t):
    x = np.array([math.cos(t), math.sin(t)])
    return (float(x @ a @ x), float(x @ b @ x))


E = [image(A, B, t) for t in TS]
for t, (u, v) in zip(TS, E):
    assert abs(u - (1.5 + 0.5 * math.cos(2 * t))) < 1e-12
    assert abs(v - (0.25 - 0.25 * math.cos(2 * t) + math.sin(2 * t))) < 1e-12
ANG = [math.atan2(v, u) for u, v in E]
LO, HI = min(ANG), max(ANG)
XR, YB, YT = 2.55, -1.15, 1.85


def hit(ang):
    """The point where the ray from 0 at angle ang leaves the box u <= XR, YB <= v <= YT."""
    d = (math.cos(ang), math.sin(ang))
    t = min(XR / d[0], (YT / d[1]) if d[1] > 0 else (YB / d[1]) if d[1] < 0 else math.inf)
    return (t * d[0], t * d[1])


P_LO, P_HI = hit(LO), hit(HI)
WEDGE = [(0.0, 0.0), P_LO]
if P_LO[0] < XR - 1e-9:
    WEDGE.append((XR, YB))
if P_HI[0] < XR - 1e-9:
    WEDGE.append((XR, YT))
WEDGE.append(P_HI)

A2 = np.array([[1.0, 0.0], [0.0, 0.0]])
B2 = np.array([[0.0, 1.0], [1.0, 0.0]])
E2 = [image(A2, B2, t) for t in TS]
for t, (u, v) in zip(TS, E2):
    assert abs(u - (0.5 + 0.5 * math.cos(2 * t))) < 1e-12 and abs(v - math.sin(2 * t)) < 1e-12

ALT = ("Two panels in the (u, v) plane. Left: a tilted ellipse to the right of the origin, between u = 1 and u = 2, "
       "and a shaded wedge from the origin that holds the ellipse and touches it along two rays. Right: an ellipse "
       "through the origin, and the shaded open half-plane u > 0; the v axis is dashed because it is not in the set, "
       "except for the origin, which is a filled dot.")


@figure("c17-cprg-dines", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def dines(a, b):
    a.view(-0.4, 2.7, -1.2, 1.9)
    a.region(WEDGE, color="accent", k=0.88, edge=None, width=0)
    a.segment((0, 0), P_LO, color="accent", width=0.8)
    a.segment((0, 0), P_HI, color="accent", width=0.8)
    a.region(E, color="accent", k=0.7, edge="accent", width=1.2)
    a.segment((-0.3, 0), (2.6, 0), color="muted", width=0.5, arrow="->")
    a.segment((0, -1.1), (0, 1.8), color="muted", width=0.5, arrow="->")
    a.label((2.6, 0), "u", pos="below", gap=3)
    a.label((0, 1.8), "v", pos="left", gap=3)
    a.label((1.5, 0.25), "E", pos="center", gap=0)
    a.point((0, 0), "", pos="left")
    a.caption = r"$W$ is the cone over $E$"

    b.view(-0.9, 2.2, -1.5, 1.6)
    b.region([(0.0, -1.4), (2.1, -1.4), (2.1, 1.5), (0.0, 1.5)], color="accent", k=0.88, edge=None, width=0)
    b.segment((0, -1.4), (0, 1.5), color="accent", width=0.8, dash="dashed")
    b.path(E2, color="accent", width=1.2, closed=True)
    b.segment((-0.8, 0), (2.1, 0), color="muted", width=0.5, arrow="->")
    b.label((2.1, 0), "u", pos="below", gap=3)
    b.label((0, 1.5), "v", pos="left", gap=3)
    b.point((0, 0), "0", pos="above left")
    b.caption = r"$W = \{ u > 0 \} \cup \{ 0 \}$"
