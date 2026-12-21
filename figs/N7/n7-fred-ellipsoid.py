"""N7, Chapter 9, fig:fred-ellipsoid. The unit ball of R^3 and its image under diag(1, 1/2, 1/4).

The image of the ball under a diagonal map D with positive entries is the ellipsoid with these semi-axes. Each panel
draws the outline of the solid as seen by the camera, and the three circles (or ellipses) in the coordinate planes,
solid on the visible side and dashed behind. For the orthographic camera with the eye direction w, the outline of
the ellipsoid is the image under D of the great circle orthogonal to D^{-1} w. The program checks that the points of
this outline have their normals orthogonal to w, and that D maps the sphere onto the ellipsoid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

VIEW = (-55.0, 22.0)
DS = (np.array([1.0, 1.0, 1.0]), np.array([1.0, 0.5, 0.25]))
CAM = Camera(*VIEW)
W = CAM.eye
T = np.linspace(0, 2 * math.pi, 241)


def great_circle(n):
    """The unit circle orthogonal to n."""
    n = n / np.linalg.norm(n)
    u = np.cross(n, [0.0, 0.0, 1.0] if abs(n[2]) < 0.9 else [1.0, 0.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    return np.outer(np.cos(T), u) + np.outer(np.sin(T), v)


def outline(d):
    return great_circle(W / d) * d


for d in DS:
    pts = outline(d)
    assert np.allclose(np.sum((pts / d) ** 2, axis=1), 1)        # on the ellipsoid
    assert np.allclose((pts / d ** 2) @ W, 0, atol=1e-12)         # the normal is orthogonal to the eye
COORD = [np.stack([np.cos(T), np.sin(T), 0 * T], axis=1), np.stack([np.cos(T), 0 * T, np.sin(T)], axis=1),
         np.stack([0 * T, np.cos(T), np.sin(T)], axis=1)]

ALT = ("Two panels drawn in space at the same scale. Left: the unit ball of R^3, a round outline with the three "
       "great circles in the coordinate planes, the hidden halves dashed. Right: the image of the ball under the "
       "diagonal map with the entries 1, 1/2 and 1/4, an ellipsoid flattened along the second and much more along "
       "the third axis, with the images of the three circles. Its semi-axes are marked 1, 1/2 and 1/4.")


def runs(pts, vis):
    """The pieces of a closed curve where vis is constant."""
    out, start = [], 0
    for i in range(1, len(pts)):
        if vis[i] != vis[start]:
            out.append((pts[start:i + 1], bool(vis[start])))
            start = i
    out.append((pts[start:], bool(vis[start])))
    return out


def solid(c, d, caption):
    c.region([CAM.project(p) for p in outline(d)], color="accent", k=0.9)
    c.path(outline(d), color="accent", width=1.0)
    for circ in COORD:
        pts = circ * d
        vis = ((pts / d ** 2) @ W) >= 0
        for piece, front in runs(pts, vis):
            c.path(piece, color="ink" if front else "muted", width=0.5, dash="solid" if front else "dashed")
    for k, lab in enumerate(("1", r"\tfrac12", r"\tfrac14")):
        e = np.zeros(3)
        e[k] = d[k]
        c.segment(np.zeros(3), e, color="ink", width=0.5)
        if d[1] < 1:
            c.label(e, lab, pos=("below left", "below right", "above")[k], size="scriptsize", gap=2,
                    halo=True)
    c.point(np.zeros(3), r=1.0)
    c.caption = caption


@figure("n7-fred-ellipsoid", size=(FULL, 2.0), panels=2, view=VIEW, alt=ALT)
def ellipsoid(a, b):
    solid(a, DS[0], "the unit ball")
    solid(b, DS[1], r"its image under $\operatorname{diag}(1, \frac12, \frac14)$")
