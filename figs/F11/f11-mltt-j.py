"""F11, Chapter 1, fig:mltt-j. Path induction with two free ends: both ends of a path slide to one point of it.

The path p from x to y is a cubic Bezier curve, sampled at N parameters. Each of the three panels keeps the part
of p between the parameters 1/2 - r and 1/2 + r, for r = 1/2, 1/4 and 0, so the two free ends move towards the
middle point m = p(1/2). The program checks that the first panel keeps all of p, that the kept length falls from
panel to panel, that both ends move in each step, and that the last kept part is the single point m.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1.15
W = FULL / 3                   # the width of a panel
RADII = (0.5, 0.25, 0.0)       # half the parameter interval that each panel keeps
N = 61                         # samples of p; the middle sample is m


def bezier(p0, p1, p2, p3, n=N):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def path(x0):
    return bezier((x0 + 0.15, 0.55), (x0 + 0.5, 1.25), (x0 + 1.0, 0.05), (x0 + 1.45, 0.8))


def kept(pts, r):
    mid = (N - 1) // 2
    k = int(round(r * (N - 1)))
    return pts[mid - k: mid + k + 1]


def length(pts):
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()) if len(pts) > 1 else 0.0


P0 = path(0.0)
PARTS = [kept(P0, r) for r in RADII]
assert len(PARTS[0]) == N and np.allclose(PARTS[0][0], P0[0]) and np.allclose(PARTS[0][-1], P0[-1])
assert length(PARTS[0]) > length(PARTS[1]) > length(PARTS[2]) == 0.0
for u, v in zip(PARTS, PARTS[1:]):
    assert not np.allclose(u[0], v[0]) and not np.allclose(u[-1], v[-1])        # both ends move
assert len(PARTS[2]) == 1 and np.allclose(PARTS[2][0], P0[(N - 1) // 2])          # one point, m
assert all(path(i * W + 0.05)[:, 0].max() < (i + 1) * W for i in range(3))       # each path in its panel
BELOW = (r"C(x, y, p)", None, r"c(m) : C(m, m, \mathrm{ref\mkern1mu l}_m)")
ALT = ("Three panels. On the left a curved path p from a point x to a point y, with the motive C of x, y, p "
       "written below. In the middle both ends have slid along p towards a point m in its middle, and the outer "
       "parts of p are dashed. On the right the two ends have met at m, the path is the constant path refl m, "
       "and the case c of m, an element of C of m, m, refl m, is written below. Arrows lead from each panel to "
       "the next.")


@figure("f11-mltt-j", size=(FULL, H), alt=ALT)
def j_figure(c):
    c.view(0, FULL, 0, H)
    for i, r in enumerate(RADII):
        x0 = i * W + 0.05
        pts = path(x0)
        part = kept(pts, r)
        lo = (N - 1) // 2 - (len(part) - 1) // 2
        hi = lo + len(part) - 1
        if r < 0.5:
            c.curve(pts[: lo + 1], color="muted", width=0.5, dash="dashed")
            c.curve(pts[hi:], color="muted", width=0.5, dash="dashed")
        if len(part) > 1:
            c.curve(part, color="series1", width=0.9)
            k = (len(part) - 1) // 2
            q = (len(part) - 1) // 4
            c.path([part[q - 1], part[q + 1]], color="series1", width=0.9, arrow="->")
            c.label(part[k] + np.array([0.0, 0.08]), "p", pos="above", color="series1", size="footnotesize")
            c.point(part[0], "x" if r == 0.5 else None, pos="left", color="series2")
            c.point(part[-1], "y" if r == 0.5 else None, pos="right", color="series2")
            if r < 0.5:
                c.point(pts[(N - 1) // 2], "m", pos="below right", color="ink", hollow=True)
        else:
            m = part[0]
            c.point(m, None, color="series2")
            c.label((m[0] + 0.04, m[1] - 0.1), "m", pos="below right", color="series2")
            c.circle(m, 0.08, color="series1", width=0.7)
            c.label((m[0] - 0.06, m[1] + 0.08), r"\mathrm{ref\mkern1mu l}_m", pos="above left",
                    color="series1", size="footnotesize")
        if BELOW[i]:
            c.label((i * W + W / 2, 0.06), BELOW[i], pos="center", size="footnotesize")
        if i < 2:
            c.arrow(((i + 1) * W - 0.22, H - 0.1), ((i + 1) * W + 0.02, H - 0.1), color="muted", width=0.6)
