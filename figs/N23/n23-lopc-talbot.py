"""N23, Chapter 10, fig:lopc-talbot. The contour of the modified Talbot method for N = 16, t = 1, and the size of e^s."""

import math

from mhb.figlib import FULL, figure, tint

N = 16


def s(theta):
    a = 0.6407 * theta
    cot = 1 / 0.6407 if theta == 0 else theta / math.tan(a)
    return N * (-0.6122 + 0.5017 * cot), N * 0.2645 * theta


NODES = [s(-math.pi + (2 * k + 1) * math.pi / N) for k in range(N)]
CURVE = [s(math.pi * (j - 200) / 200) for j in range(401)]
assert abs(CURVE[0][0] + 1.358 * N) < 0.02
assert all(abs(NODES[k][0] - NODES[N - 1 - k][0]) < 1e-9 for k in range(N))
assert max(x for x, _ in NODES) > 0 and math.exp(CURVE[0][0]) < 1e-9
# the poles +i and -i lie to the left of the contour
assert min(CURVE, key=lambda p: abs(p[1] - 1))[0] > 1

X0, X1, Y = -24.0, 6.0, 14.5
STEP = 2 * math.log(10)

ALT = ("The plane of s with vertical bands that get darker from left to right. A curve comes from the lower left, goes "
       "around the origin on the right side and returns to the upper left. Sixteen dots lie on it. Two crosses near the "
       "origin, one above and one below the real axis, are inside the curve. The borders of the bands have the labels 10 to "
       "the power minus 8, minus 6, minus 4, minus 2 and 1.")


@figure("n23-lopc-talbot", size=(FULL * 0.9, 3.6), aspect="auto", alt=ALT)
def talbot(c):
    c.view(X0, X1, -Y, Y)
    edges = [X0] + [-STEP * k for k in (4, 3, 2, 1, 0)] + [X1]
    for k in range(6):
        a, b = edges[k], edges[k + 1]
        if k:
            c.path([(a, -Y), (b, -Y), (b, Y), (a, Y)], color=None, closed=True, fill=tint("series1", 0.97 - 0.09 * k), layer=1)
    c.segment((X0, 0), (X1, 0), color="muted", width=0.5)
    c.segment((0, -Y), (0, Y), color="muted", width=0.5)
    for k in range(5):
        c.label((-STEP * k, -Y), f"10^{{-{2 * k}}}" if k else "1", pos="above" if k else "above left", size="scriptsize",
                gap=3)
    c.path(CURVE, color="series2", width=1.3)
    c.path(CURVE[268:278], color="series2", width=1.3, arrow="->")
    for p in NODES:
        c.point(p, color="ink", r=1.9)
    for y in (1, -1):
        c.segment((-0.3, y - 0.36), (0.3, y + 0.36), color="series3", width=1.3)
        c.segment((-0.3, y + 0.36), (0.3, y - 0.36), color="series3", width=1.3)
    c.label((0, 1), "i", pos="left", size="footnotesize", color="series3", gap=5)
    c.label((0, -1), "-i", pos="left", size="footnotesize", color="series3", gap=5)
    c.label((X0 + 1, Y - 1.4), "s", pos="center", size="small")
