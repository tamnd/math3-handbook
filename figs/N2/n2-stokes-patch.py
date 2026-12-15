"""N2, Chapter 15, fig:sg-stokes-patch.

(a) The rectangle R = [0, 1]^2 of the (u, v)-plane with its positively oriented boundary, an arrow on each side, and
the point (0.5, 0.5). (b) The patch r(u, v) = (u, v, f(u, v)) with f(u, v) = 0.3 + 0.4 sin(2.5 u) cos(2 v), the
boundary curve r(boundary of R) with an arrow at the image of the middle of each side, pointing the way of the arrow
in (a), the dashed square R in the plane z = 0 below it, and the normal N = r_u x r_v = (-f_u, -f_v, 1) at r(0.5,
0.5), at 0.45 times its length.

The method: the program draws the cells of the patch from back to front, then the boundary curve, the arrows and N on
top. It checks that the visible side is the side of N at each cell (so no cell hides another one and the boundary
curve is in view), that N at (0.5, 0.5) agrees with central differences, and that the boundary of R turns
counterclockwise (its signed area is 1).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

VIEW = (-55, 44)


def f(u, v):
    return 0.3 + 0.4 * math.sin(2.5 * u) * math.cos(2 * v)


def r(u, v):
    return np.array([u, v, f(u, v)])


def normal(u, v):
    fu = 0.4 * 2.5 * math.cos(2.5 * u) * math.cos(2 * v)
    fv = -0.8 * math.sin(2.5 * u) * math.sin(2 * v)
    return np.array([-fu, -fv, 1.0])


H = 1e-6
RU = (r(0.5 + H, 0.5) - r(0.5 - H, 0.5)) / (2 * H)
RV = (r(0.5, 0.5 + H) - r(0.5, 0.5 - H)) / (2 * H)
assert np.allclose(np.cross(RU, RV), normal(0.5, 0.5), atol=1e-6)
CORNERS = [(0, 0), (1, 0), (1, 1), (0, 1)]
assert sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(CORNERS, CORNERS[1:] + CORNERS[:1])) / 2 == 1
SIDES = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))]
ALT = ("Two panels. Left: a unit square in the u v plane with an arrow on each side; the arrows run "
       "counterclockwise. Right: a gently waving surface above a dashed square, seen from above at an angle; its "
       "edge carries four arrows that follow the arrows of the left square, and an arrow N stands up from the "
       "middle of the surface.")


@figure("n2-stokes-patch", size=(FULL, 2.4), panels=2, view=VIEW, share=False, ratios=(1, 1.5), alt=ALT)
def patch(a, b):
    a.axes(0, 1.2, 0, 1.2, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,))
    a.region(CORNERS, color="accent", k=0.85)
    a.polygon(CORNERS, color="ink", width=1.1)
    for p, q in SIDES:
        p, q = np.array(p, float), np.array(q, float)
        a.arrow(0.45 * p + 0.55 * q, 0.4 * p + 0.6 * q, color="ink", width=1.1)
    a.point((0.5, 0.5))
    a.label((0.5, 0.5), "R", pos="below right")
    a.caption = r"$R$ and $\partial R$"
    cam = b.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    b.path([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], color="muted", width=0.5, dash="dashed", closed=True)
    quads = []
    n = 24
    g = np.linspace(0, 1, n + 1)
    for i in range(n):
        for j in range(n):
            pts = [r(g[i], g[j]), r(g[i + 1], g[j]), r(g[i + 1], g[j + 1]), r(g[i], g[j + 1])]
            nn = normal((g[i] + g[i + 1]) / 2, (g[j] + g[j + 1]) / 2)
            nn /= np.linalg.norm(nn)
            assert nn @ cam.eye > 0
            k = 0.62 + 0.3 * max(0.0, float(nn @ light))
            quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        b.path(cam.project(np.array(pts)), color=tint("accent", k - 0.05), width=0.12, closed=True,
               fill=tint("accent", k))
    s = np.linspace(0, 1, 41)
    for p, q in SIDES:
        p, q = np.array(p, float), np.array(q, float)
        b.path([r(*((1 - t) * p + t * q)) for t in s], color="ink", width=1.1)
        b.path([r(*(0.5 * p + 0.5 * q)), r(*(0.45 * p + 0.55 * q))], color="ink", width=1.1, arrow="->")
    P = r(0.5, 0.5)
    N = normal(0.5, 0.5)
    b.path([P, P + 0.45 * N], color="ink", width=1.0, arrow="->")
    b.point(P)
    b.label(P + 0.45 * N, r"\mathbf{N}", pos="above")
    b.label(r(1, 0.2), r"\mathbf{r}(\partial R)", pos="below right")
    b.caption = r"the patch $\mathbf{r}(R)$"
