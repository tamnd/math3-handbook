"""T8, Chapter 2, fig:dcfr-geodesic. The sails of sqrt 2 and of (3 + sqrt 2)/7, and the map between them.

The corners of the sails are the points (q_n, p_n). The matrix (1 1; 2 1) sends sqrt 2 to (3 + sqrt 2)/7, and as a map of
the plane it is (q, p) -> (2p + q, p + q). The program checks that it sends the corners (1, 1), (2, 3), (5, 7) to corners,
that the corners are convergents, and that no lattice point lies between a sail and its line.
"""

from math import sqrt

from mhb.figlib import FULL, figure

R = sqrt(2)
S = (3 + R) / 7
assert abs((R + 1) / (2 * R + 1) - S) < 1e-12


def convergents(a):
    p0, q0, p, q = 1, 0, a[0], 1
    out = [(q0, p0), (q, p)]
    for x in a[1:]:
        p0, q0, p, q = p, q, x * p + p0, x * q + q0
        out.append((q, p))
    return out


LEFT = convergents([1, 2, 2, 2, 2, 2])
RIGHT = convergents([0, 1, 1, 1, 2, 2, 2])
IMAGE = {(1, 1): (3, 2), (2, 3): (8, 5), (5, 7): (19, 12)}
assert all((2 * p + q, p + q) == v and (q, p) in LEFT and v in RIGHT for (q, p), v in IMAGE.items())


def sails(conv, x):
    """The points of the convergents above and below the line of slope x, with the axis points first."""
    up = [(q, p) for q, p in conv if p > x * q]
    low = [(1, 0)] + [(q, p) for q, p in conv if p < x * q and (q, p) != (1, 0)]
    return up, low


def cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


for conv, x in ((LEFT, R), (RIGHT, S)):
    up, low = sails(conv, x)
    for q in range(0, 25):
        for p in range(0, 25):
            if (q, p) != (0, 0):
                broken, s = (up, 1) if p > x * q else (low, -1)
                assert all(s * cross(a, b, (q, p)) >= 0 for a, b in zip(broken, broken[1:]))

ALT = ("Two panels with lattice points and a line through the origin. Left: the line of slope 1.41 with a broken line above "
       "it through (0, 1) and (2, 3) and one below it through (1, 0), (1, 1) and (5, 7). Right: the line of slope 0.63 "
       "with the corners (3, 2) and (19, 12) above it and (8, 5) below it. The corners A, B, C on the left go to A', B', C' on "
       "the right.")


def panel(c, conv, x, w, h, names, line):
    c.view(-0.05 * w, 1.05 * w, -0.05 * h, 1.05 * h)
    for q in range(0, w + 1):
        for p in range(0, h + 1):
            c.point((q, p), color="light", r=0.5)
    c.axes(0, w, 0, h, xlabel="q", ylabel="p", xticks=[], yticks=[], over=0.02 * w)
    t = min(w, h / x)
    c.segment((0, 0), (t, x * t), color="ink", width=0.7)
    up, low = sails(conv, x)
    for pts, col in ((up, "series1"), (low, "series2")):
        cut = [p for p in pts if p[0] <= w and p[1] <= h]
        if len(cut) < len(pts):   # go on toward the next corner up to the frame
            a, b = cut[-1], pts[len(cut)]
            s = min((w - a[0]) / (b[0] - a[0]), (h - a[1]) / (b[1] - a[1]), 1)
            cut = cut + [(a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1]))]
        c.path(cut, color=col, width=0.9, dash="solid" if col == "series1" else "dashed")
        for p in pts:
            if p in names:
                nm, where = names[p]
                c.point(p, color=col, r=1.9)
                c.label(p, nm, pos=where, size="scriptsize", halo=True)
            elif p[0] <= w and p[1] <= h:
                c.point(p, color=col, r=1.2)


@figure("t8-dcfr-geodesic", size=(FULL, 2.6), panels=2, aspect="auto", ratios=(1, 1.7), alt=ALT)
def plot(a, b):
    panel(a, LEFT, R, 7, 9, {(1, 1): ("A", "right"), (2, 3): ("B", "above left"), (5, 7): ("C", "below right")}, "")
    panel(b, RIGHT, S, 21, 13, {(3, 2): ("A'", "above left"), (8, 5): ("B'", "below right"),
                                (19, 12): ("C'", "above left")}, "")
