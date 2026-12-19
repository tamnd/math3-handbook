"""N2, Chapter 14, fig:surf-area-element.

The area element. The left panel is the parameter domain [0, 2] x [0, 1.5] with a grid of step 0.5 and the small
rectangle [u0, u0 + du] x [v0, v0 + dv] with (u0, v0) = (1, 0.5) and du = dv = 0.5. The right panel is the patch
r(u, v) = (u, v, 0.6 + 0.4 sin(1.5 u) cos(1.2 v)) with the images of the grid lines, the curved image of the small
rectangle, and the parallelogram on du r_u and dv r_v at the corner r(u0, v0), which lies in the tangent plane.

The method: the program draws the patch as small cells from back to front, the image of the small rectangle darker,
then the grid curves, the parallelogram and the two arrows on top. It checks that the area of the parallelogram,
|r_u x r_v| du dv, is within 5 percent of the area of the curved piece, computed with a fine midpoint rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

U1, V1 = 2.0, 1.5
U0, V0, DU, DV = 1.0, 0.5, 0.5, 0.5
VIEW = (-58, 40)


def r(u, v):
    return np.array([u, v, 0.6 + 0.4 * math.sin(1.5 * u) * math.cos(1.2 * v)])


def ru(u, v):
    return np.array([1.0, 0.0, 0.6 * math.cos(1.5 * u) * math.cos(1.2 * v)])


def rv(u, v):
    return np.array([0.0, 1.0, -0.48 * math.sin(1.5 * u) * math.sin(1.2 * v)])


P = r(U0, V0)
A = DU * ru(U0, V0)
B = DV * rv(U0, V0)
m = 200
h = DU / m
piece = sum(np.linalg.norm(np.cross(ru(U0 + (i + 0.5) * h, V0 + (j + 0.5) * h), rv(U0 + (i + 0.5) * h,
                                                                                   V0 + (j + 0.5) * h)))
            for i in range(m) for j in range(m)) * h * h
par = float(np.linalg.norm(np.cross(A, B)))
assert abs(par - piece) < 0.05 * piece
ALT = ("Two panels. On the left, a rectangle in the plane with the axes u and v, cut by a grid into small squares; "
       "one small square with the corner (u0, v0) and the sides delta u and delta v is shaded. On the right, a "
       "wavy surface in space with the images of the grid lines. The image of the shaded square is a darker curved "
       "piece. From its corner two arrows, delta u times r_u and delta v times r_v, span a flat parallelogram that "
       "nearly covers the curved piece.")


@figure("n2-surface-area-element", size=(FULL, 2.4), panels=2, view=VIEW, share=False, ratios=(0.85, 1.3), alt=ALT)
def element(left, right):
    left.axes(0, 2.4, 0, 1.9, xlabel="u", ylabel="v", xticks=[], yticks=[])
    left.region([(0, 0), (U1, 0), (U1, V1), (0, V1)], color="accent", k=0.9)
    for u in np.arange(0, U1 + 1e-9, 0.5):
        left.segment((u, 0), (u, V1), color="muted", width=0.3)
    for v in np.arange(0, V1 + 1e-9, 0.5):
        left.segment((0, v), (U1, v), color="muted", width=0.3)
    left.region([(U0, V0), (U0 + DU, V0), (U0 + DU, V0 + DV), (U0, V0 + DV)], color="accent", k=0.55,
                edge="accent", width=0.8)
    left.point((U0, V0))
    left.label((U0, V0), r"(u_0, v_0)", pos="below left", gap=3.5, halo=True)
    left.label((U0 + DU / 2, V0 + DV), r"\Delta u", pos="above")
    left.label((U0 + DU, V0 + DV / 2), r"\Delta v", pos="right")
    cam = right.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    quads = []
    nu, nv = 32, 24
    for i in range(nu):
        for j in range(nv):
            u0, u1 = U1 * i / nu, U1 * (i + 1) / nu
            v0, v1 = V1 * j / nv, V1 * (j + 1) / nv
            pts = [r(u0, v0), r(u1, v0), r(u1, v1), r(u0, v1)]
            n = np.cross(ru((u0 + u1) / 2, (v0 + v1) / 2), rv((u0 + u1) / 2, (v0 + v1) / 2))
            n /= np.linalg.norm(n)
            inside = U0 <= u0 < U0 + DU and V0 <= v0 < V0 + DV
            k = (0.45 if inside else 0.68) + 0.25 * max(0.0, float(n @ light))
            quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        right.path(cam.project(np.array(pts)), color=tint("accent", k), width=0.1, closed=True,
                   fill=tint("accent", k))
    s = np.linspace(0, 1, 50)
    for u in np.arange(0, U1 + 1e-9, 0.5):
        right.path([r(u, V1 * a) for a in s], color="muted", width=0.3)
    for v in np.arange(0, V1 + 1e-9, 0.5):
        right.path([r(U1 * a, v) for a in s], color="muted", width=0.3)
    right.path(cam.project(np.array([P, P + A, P + A + B, P + B])), color="ink", width=0.5, dash="dashed",
               closed=True)
    right.path([P, P + A], color="ink", width=1.0, arrow="->")
    right.path([P, P + B], color="ink", width=1.0, arrow="->")
    right.label(P + A, r"\Delta u \, \mathbf{r}_u", pos="below right")
    right.label(P + B, r"\Delta v \, \mathbf{r}_v", pos="above right", halo=True)
    right.point(P, r"\mathbf{r}(u_0, v_0)", pos="below left")
