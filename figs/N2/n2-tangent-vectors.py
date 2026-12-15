"""N2, Chapter 14, fig:surf-tangent-vectors.

The paraboloid z = 2 - (x^2 + y^2)/2 over the square [-1.5, 1.5]^2, as the graph patch r(x, y) = (x, y, f(x, y)). At
the point p = r(0.6, 0.4) = (0.6, 0.4, 1.74) the two velocities r_x = (1, 0, -0.6) and r_y = (0, 1, -0.4) of the
coordinate curves (drawn from the parameter -0.4 to 1.5), the parallelogram that they span in the tangent plane, and
the normal N = r_x x r_y = (0.6, 0.4, 1).

The method: the program draws the graph as small cells from back to front, then the two coordinate curves through p,
the parallelogram and the three arrows on top. The paraboloid is concave, so the tangent plane lies above it and
nothing hides the parallelogram. The drawn parts of the coordinate curves face the eye, and the paraboloid bounds a
convex body, so nothing hides them either. It checks the values of r_x, r_y and N with differences, that N is
orthogonal to r_x and r_y, and that the tangent plane lies above the graph at the corners of the parallelogram.
"""

import numpy as np

from mhb.figlib import figure, tint

X0, Y0 = 0.6, 0.4
L = 1.5
VIEW = (45, 12)


def f(x, y):
    return 2 - (x * x + y * y) / 2


def r(x, y):
    return np.array([x, y, f(x, y)])


P = r(X0, Y0)
H = 1e-6
RX = (r(X0 + H, Y0) - r(X0 - H, Y0)) / (2 * H)
RY = (r(X0, Y0 + H) - r(X0, Y0 - H)) / (2 * H)
N = np.cross(RX, RY)
assert abs(P[2] - 1.74) < 1e-12
assert np.allclose(RX, (1, 0, -0.6), atol=1e-8) and np.allclose(RY, (0, 1, -0.4), atol=1e-8)
assert np.allclose(N, (0.6, 0.4, 1), atol=1e-8) and abs(N @ RX) < 1e-8 and abs(N @ RY) < 1e-8
PAR = [P, P + RX, P + RX + RY, P + RY]
for q in PAR[1:]:
    assert q[2] > f(q[0], q[1])
ALT = ("A dome-shaped surface, drawn as a shaded net of small cells. At a marked point p on the dome two arrows "
       "r_x and r_y run along the two grid curves through p and span a light parallelogram that touches the "
       "dome at p. A third arrow N stands up from p, at right angles to the parallelogram.")


@figure("n2-tangent-vectors", size=(3.6, 2.8), view=VIEW, alt=ALT)
def tangent(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    quads = []
    n = 24
    g = np.linspace(-L, L, n + 1)
    for i in range(n):
        for j in range(n):
            pts = [r(g[i], g[j]), r(g[i + 1], g[j]), r(g[i + 1], g[j + 1]), r(g[i], g[j + 1])]
            xm, ym = (g[i] + g[i + 1]) / 2, (g[j] + g[j + 1]) / 2
            nn = np.array([xm, ym, 1.0]) / np.linalg.norm([xm, ym, 1.0])
            k = 0.62 + 0.3 * max(0.0, float(nn @ light))
            quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        c.path(cam.project(np.array(pts)), color=tint("accent", k - 0.06), width=0.15, closed=True,
               fill=tint("accent", k))
    s = np.linspace(-0.4, L, 61)
    for q in [r(x, Y0) for x in s] + [r(X0, y) for y in s]:
        assert np.array([q[0], q[1], 1.0]) @ cam.eye > 0
    c.path([r(x, Y0) for x in s], color="muted", width=0.6)
    c.path([r(X0, y) for y in s], color="muted", width=0.6)
    c.path(cam.project(np.array(PAR)), color="muted", width=0.4, closed=True, fill=tint("accent", 0.88),
           opacity=0.75)
    c.path([P, P + RX], color="ink", width=1.0, arrow="->")
    c.path([P, P + RY], color="ink", width=1.0, arrow="->")
    c.path([P, P + N], color="accent", width=1.1, arrow="->")
    c.label(P + RX, r"\mathbf{r}_x", pos="below left")
    c.label(P + RY, r"\mathbf{r}_y", pos="below right")
    c.label(P + N, r"\mathbf{N}", pos="above")
    c.point(P, r"\mathbf{p}", pos="left")
