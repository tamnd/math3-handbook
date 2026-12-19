"""N7, Chapter 1, fig:bsp-riesz-lemma. A line, the unit sphere and the points far from the line, in R^2 with the
norm ||(a, b)||_1 = |a| + |b|.

The line is M = {t(2, 1)}. The distance from (a, b) to M is the minimum over t of |a - 2t| + |b - t|, a convex
function of t with its corners at t = a/2 and t = b, so the distance is |a - 2b|/2. The shaded strip holds the points
at distance less than theta = 0.9 from M. The parts of the unit sphere outside the strip are drawn thick; they are
near (0, 1) and (0, -1), the two unit vectors at distance exactly 1. The program checks the formula for the distance
by a search over t, and the largest distance from M on the sphere.
"""

from mhb.figlib import figure

THETA = 0.9


def dist(a, b):
    return abs(a - 2 * b) / 2


def dist_search(a, b):
    return min(abs(a - 2 * t) + abs(b - t) for t in [-3 + i / 2000 for i in range(12001)])


for a, b in [(0, 1), (1, 0), (0.3, -0.7), (-0.6, 0.4), (2, 1), (1.5, -1)]:
    assert abs(dist(a, b) - dist_search(a, b)) < 1e-3


def sphere(n=4000):
    pts = []
    for i in range(n):
        s = 4 * i / n
        k, r = int(s), s - int(s)
        corners = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)]
        (x0, y0), (x1, y1) = corners[k], corners[k + 1]
        pts.append((x0 + r * (x1 - x0), y0 + r * (y1 - y0)))
    return pts


SPH = sphere()
assert abs(max(dist(a, b) for a, b in SPH) - 1) < 1e-12 and dist(0, 1) == 1 and dist(0, -1) == 1
FAR = [(a, b) for a, b in SPH if dist(a, b) >= THETA]
assert all(abs(a) <= 0.2 + 1e-9 for a, b in FAR)


def clip(poly, keep):
    """Cut a convex polygon by the half-plane keep(p) >= 0 (Sutherland-Hodgman)."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        kp, kq = keep(p), keep(q)
        if kp >= 0:
            out.append(p)
        if kp * kq < 0:
            t = kp / (kp - kq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


W = 1.5
BOX = [(-W, -W), (W, -W), (W, W), (-W, W)]
STRIP = clip(clip(BOX, lambda p: 2 * THETA - (p[0] - 2 * p[1])), lambda p: 2 * THETA + (p[0] - 2 * p[1]))

ALT = ("A square standing on its corner, the unit sphere of the norm |a| + |b|, with its corners at (1, 0), (0, 1), "
       "(-1, 0) and (0, -1). A line M through the origin and the point (2, 1) lies in the middle of a shaded strip, "
       "the points at distance less than 0.9 from M. Only two short pieces of the square, around its top corner "
       "(0, 1) and its bottom corner (0, -1), lie outside the strip; they are drawn thick, and the two corners are "
       "marked as the points at distance 1 from M.")


@figure("n7-bsp-riesz-lemma", size=(2.7, 2.7), aspect="equal", alt=ALT)
def riesz(c):
    c.view(-W, W, -W, W)
    c.region(STRIP, color="accent", k=0.85)
    c.line((0, 0), (2, 1), color="ink", width=0.9)
    c.path(SPH[::40], color="ink", width=0.7, closed=True)
    top = [(a, b) for a, b in FAR if b > 0]
    bot = [(a, b) for a, b in FAR if b < 0]
    for part in (top, bot):
        part.sort()
        c.path(part, color="accent", width=2.2)
    c.point((0, 1), r=1.7, color="accent")
    c.point((0, -1), r=1.7, color="accent")
    c.label((0, 1), "x", pos="above", size="footnotesize", gap=3)
    c.label((0, -1), "-x", pos="below", size="footnotesize", gap=3)
    c.label((1.3, 0.65), "M", pos="below right", size="footnotesize", gap=2)
    c.point((0, 0), r=1.2)
