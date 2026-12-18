"""N6, Chapter 4, fig:mfn-preimage. The set {f > t} of a function of two variables.

f(x, y) = exp(-(x^2 + 2y^2)) + 0.6 exp(-((x - 1.8)^2 + y^2)/0.3), a large bump at the origin and a smaller one at
(1.8, 0), and t = 0.5. Left: the graph of f along y = 0, with the line at height t and the two intervals of the x-axis
where f > t. Right: the set {f > t} in the plane. Each of its two pieces is star-shaped about the top of its bump,
so its boundary is found on 180 rays from that point: the first radius at which f falls to t, by bisection.

The program checks that the two pieces are apart, that the dip of f between the bumps on y = 0 is below t, and
that the boundary points have f = t.
"""

import math

from mhb.figlib import FULL, figure

T = 0.5
C = 1.8


def f(x, y):
    return math.exp(-(x * x + 2 * y * y)) + 0.6 * math.exp(-((x - C) ** 2 + y * y) / 0.3)


def boundary(cx, cy, k=180):
    pts = []
    for j in range(k):
        a = 2 * math.pi * j / k
        dx, dy = math.cos(a), math.sin(a)
        r = 0.0
        while f(cx + r * dx, cy + r * dy) > T:
            r += 0.01
        lo, hi = r - 0.01, r
        for _ in range(40):
            mid = (lo + hi) / 2
            if f(cx + mid * dx, cy + mid * dy) > T:
                lo = mid
            else:
                hi = mid
        pts.append((cx + lo * dx, cy + lo * dy))
    return pts


BIG = boundary(0.0, 0.0)
SMALL = boundary(C, 0.0)
assert all(abs(f(x, y) - T) < 1e-6 for x, y in BIG + SMALL)
assert max(x for x, _ in BIG) < min(x for x, _ in SMALL)
DIP = min(f(0.3 + i * (C - 0.6) / 1000, 0) for i in range(1001))
assert DIP < T < f(C, 0)
CUTS = [x for x, y in BIG + SMALL if abs(y) < 1e-12]
LEFT = sorted(CUTS)

ALT = ("Two panels. Left: a curve over the x-axis with a tall hump at 0 and a lower hump near 1.8, cut by a dashed "
       "horizontal line at height 0.5; the two intervals of the axis under the parts of the curve above the line "
       "are drawn thick. Right: the plane with two shaded regions on the x-axis, an oval around the origin and a "
       "smaller oval around 1.8; together they are the set where f is greater than 0.5.")


@figure("n6-mfn-preimage", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def preimage(a, b):
    a.axes(-1.8, 3.0, 0, 1.1, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[0.5, 1], origin=(-1.8, 0), over=0.2)
    a.function(lambda x: f(x, 0), -1.8, 3.0, n=300, color="accent")
    a.segment((-1.8, T), (3.0, T), color="muted", width=0.5, dash="dashed")
    a.label((3.0, T), "t", pos="above", size="footnotesize")
    a.segment((LEFT[0], 0), (LEFT[1], 0), color="accent", width=2.2)
    a.segment((LEFT[2], 0), (LEFT[3], 0), color="accent", width=2.2)
    a.caption = r"$f(x, 0)$ and the height $t = 0.5$"
    b.axes(-1.8, 3.0, -1.3, 1.3, xlabel="x", ylabel="y", xticks=[-1, 1, 2], yticks=[-1, 1], zero="", over=0.2,
           xticklabels=["", "", ""])
    for x, pos in ((-1, "below left"), (1, "below right"), (2, "below right")):
        b.label((x, 0), str(x), pos=pos, size="footnotesize", gap=2.6)
    b.region(BIG, color="accent", k=0.65, edge="accent", width=0.8)
    b.region(SMALL, color="accent", k=0.65, edge="accent", width=0.8)
    b.caption = r"the set $\{f > 0.5\}$"
