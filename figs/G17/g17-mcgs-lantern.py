r"""G17, Chapter 10, fig:mcgs-lantern.

The disc L with three holes, the round curves x, y, z, and the arcs e_1, e_2, e_3. The twists are computed as maps of the plane. The
crossings of a path with three cuts from the holes to the outer circle give a word, and the cuts leave a disc. So two paths with the
same ends are homotopic in L if and only if their reduced words agree. In this way the program checks the lantern relation on
the three arcs, and that the curve drawn on the right is the image of e_1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

S3 = math.sqrt(3)
HOLES = {1: (-1.0, -1 / S3), 2: (0.0, 2 / S3), 3: (1.0, -1 / S3)}         # clockwise
OUT, R = 2.3, 0.25
STAR = (0.0, OUT)
CENTRES = {"x": (1, 2), "y": (2, 3), "z": (3, 1)}
CENTRES = {k: tuple((HOLES[i][n] + HOLES[j][n]) / 2 for n in (0, 1)) for k, (i, j) in CENTRES.items()}
R1, R2 = 1.27, 1.46
for name, m in CENTRES.items():
    d = sorted(math.dist(m, h) for h in HOLES.values())
    assert d[1] + R < R1 < R2 < d[2] - R and math.hypot(*m) + R2 < OUT


def twist(centre, r1, r2, pts):
    """The left twist in the annulus r1 <= |p - centre| <= r2."""
    p = pts - np.array(centre)
    r = np.hypot(p[:, 0], p[:, 1])
    a = np.arctan2(p[:, 1], p[:, 0]) + 2 * math.pi * np.clip((r - r1) / (r2 - r1), 0, 1)
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=1) + np.array(centre)


def smooth(knots, n=60):
    """A curve through the knots (Catmull and Rom)."""
    k = np.array(knots, float)
    k = np.vstack([2 * k[0] - k[1], k, 2 * k[-1] - k[-2]])
    out = []
    for i in range(1, len(k) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        a, b, c, d = k[i - 1: i + 3]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.vstack(out + [k[-2:-1]])


def refine(pts, n):
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    t = np.linspace(0, s[-1], n)
    return np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], axis=1)


def rim(j, deg, r=R):
    return (HOLES[j][0] + r * math.cos(math.radians(deg)), HOLES[j][1] + r * math.sin(math.radians(deg)))


ARCS = {1: smooth([STAR, (-0.95, 1.45), (-1.2, 0.35), rim(1, 100)]), 2: np.array([STAR, rim(2, 90)]),
        3: smooth([STAR, (0.95, 1.45), (1.2, 0.35), rim(3, 80)])}
CUTS = []
for j, deg in ((1, 210), (2, 50), (3, -30)):
    d = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
    CUTS.append((np.array(HOLES[j]), d))


def word(pts):
    """The reduced word of the crossings with the cuts: j or -j for the cut of the hole j."""
    found = []
    for j, (h, d) in enumerate(CUTS, 1):
        along, side = (pts - h) @ d, (pts - h) @ np.array([-d[1], d[0]])
        for i in np.nonzero((side[:-1] < 0) != (side[1:] < 0))[0]:
            s = side[i] / (side[i] - side[i + 1])
            if along[i] + s * (along[i + 1] - along[i]) > 0:
                found.append((i + s, j if side[i] < 0 else -j))
    out = []
    for _, k in sorted(found):
        if out and out[-1] == -k:
            out.pop()
        else:
            out.append(k)
    return out


def apply(names, pts):
    for name in reversed(names):
        pts = twist(CENTRES[name], R1, R2, pts)
    return pts


def right_side(pts):
    for h in HOLES.values():
        pts = twist(h, R, R + 0.02, pts)
    return twist((0, 0), OUT - 0.02, OUT, pts)


for arc in ARCS.values():
    fine = refine(arc, 400001)
    assert word(apply("xyz", fine)) == word(right_side(fine)) != word(apply("zyx", fine))


def spiral(centre, a0, a1, r0, r1, n=160):
    a, r = np.radians(np.linspace(a0, a1, n)), np.linspace(r0, r1, n)
    return np.stack([centre[0] + r * np.cos(a), centre[1] + r * np.sin(a)], axis=1)


def link(p, q, s, t, n=60):
    """The cubic curve from the end of p to the start of q with the same tangents there."""
    a, d = p[-1], q[0]
    b, c = a + s * (p[-1] - p[-2]) / math.dist(p[-1], p[-2]), d - t * (q[1] - q[0]) / math.dist(q[1], q[0])
    x = np.linspace(0, 1, n)[1:-1, None]
    return (1 - x) ** 3 * a + 3 * x * (1 - x) ** 2 * b + 3 * x * x * (1 - x) * c + x**3 * d


BIG = spiral((0, 0), 90, -242, OUT, 1.95)
SMALL = spiral(HOLES[1], 20, 50 - 360, 0.62, R)
IMAGE = np.vstack([BIG, link(BIG, SMALL, 0.6, 1.1), SMALL])
assert word(refine(IMAGE, 20001)) == word(apply("xyz", refine(ARCS[1], 400001)))

ALT = ("Three pictures of a disc with three holes, 1 at the lower left, 2 at the top and 3 at the lower right. Left: three circles x, y and "
       "z, each around two of the holes. Middle: arcs e1, e2, e3 from a point at the top of the outer circle to the three holes. Right: "
       "one curve from the same point. It runs clockwise once around all holes, then to hole 1 and clockwise once around it.")


@figure("g17-mcgs-lantern", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def lantern(l, m, r):
    for c in (l, m, r):
        c.view(-2.4, 2.4, -2.4, 2.75)
        c.circle((0, 0), OUT, color="ink", width=1.0, fill=tint("ink", 0.93))
        for j, h in HOLES.items():
            c.circle(h, R, color="ink", width=0.9, fill="white")
            c.label(h, str(j), pos="center", size="footnotesize")
    for name, color, at, pos in (("x", "series1", 165, "right"), ("y", "ink", 15, "left"), ("z", "series2", -90, "above")):
        c0 = CENTRES[name]
        q = 1.365
        l.circle(c0, q, color=color, width=1.2)
        l.label((c0[0] + q * math.cos(math.radians(at)), c0[1] + q * math.sin(math.radians(at))), name, pos=pos, color=color)
    for c in (m, r):
        c.point(STAR, "*", pos="above", r=1.7)
    for j, arc in ARCS.items():
        m.path(arc, color="series1" if j == 1 else "ink", width=1.2)
    m.label(ARCS[1][70], "e_1", pos="left", color="series1", size="footnotesize")
    m.label((0, 1.75), "e_2", pos="right", size="footnotesize", gap=1.5)
    m.label(ARCS[3][100], "e_3", pos="right", size="footnotesize")
    r.path(IMAGE, color="series1", width=1.2)
