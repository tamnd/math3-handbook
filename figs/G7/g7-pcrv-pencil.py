"""G7, Chapter 6, fig:pcrv-pencil. Six cubics s(x^3 - x) + t(y^3 - y) = 0 through the nine points of a grid.

All curves are symmetric in the origin. On the line through the origin with the direction (cos, sin) the equation is
r (A r^2 - B) = 0 with A = s cos^3 + t sin^3 and B = s cos + t sin.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

R = 1.75
MEMBERS = [(1, 0), (0, 1), (1, 1.6), (1, -1.6), (1.6, 1), (1.6, -1)]
GRID = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def f(s, t, x, y):
    return s * (x**3 - x) + t * (y**3 - y)


assert all(f(s, t, x, y) == 0 for s, t in MEMBERS for x, y in GRID)


def pieces(s, t):
    out = []
    th = np.linspace(0, np.pi, 2401) + 1e-4
    d = np.array([np.cos(th), np.sin(th)])
    r2 = (s * d[0] + t * d[1]) / (s * d[0]**3 + t * d[1]**3)
    ok = (r2 > 0) & (r2 * np.max(d**2, axis=0) < (1.1 * R)**2)
    for run in np.split(np.arange(len(th)), np.flatnonzero(np.diff(ok.astype(int))) + 1):
        if ok[run[0]] and len(run) > 2:
            pts = (np.sqrt(r2[run]) * d[:, run]).T
            if np.hypot(*pts[0]) < 0.1:       # r^2 changes its sign: the curve goes through the origin here
                pts = np.vstack([[0, 0], pts])
            if np.hypot(*pts[-1]) < 0.1:
                pts = np.vstack([pts, [0, 0]])
            assert np.allclose(f(s, t, *pts.T), 0, atol=1e-6)
            keep = [0]
            for i in range(1, len(pts)):
                if np.hypot(*(pts[i] - pts[keep[-1]])) > 0.03 or i == len(pts) - 1:
                    keep.append(i)
            out += [pts[keep], -pts[keep]]
    return out


ALT = ("Nine points of a square grid. Three horizontal and three vertical lines go through them, and so do four smooth "
       "curves of degree three.")


@figure("g7-pcrv-pencil", size=(FULL * 0.62, 2.9), alt=ALT)
def pencil(c):
    c.view(-R, R, -R, R)
    for k in (-1, 0, 1):
        c.line((k, 0), (k, 1), color="muted", width=0.6)
        c.line((0, k), (1, k), color="muted", width=0.6)
    for s, t in MEMBERS[2:]:
        for pts in pieces(s, t):
            c.path(pts, color="accent", width=1.0, dash="solid" if t > 0 else "dashed")
    for p in GRID:
        c.point(p, color="ink", r=2.0)
