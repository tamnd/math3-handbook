"""G1, Chapter 8, fig:fil-tails. The tails of a sequence that spirals in to the origin.

The points x_n = (1/n)(cos n, sin n) for n = 1, ..., 40, and the convex hulls of the tails T_1, T_3 and T_6 (of the
drawn points), tinted darker from the outside in. The hulls are found by the monotone chain method. The program
checks that each hull contains the next one (each tail contains the next), that the hull of T_k contains the later
points x_n for n up to 4000 (so the drawn hull is the hull of the whole tail, with its limit 0), and that the dashed
disc of radius 0.2 about the origin contains the tail T_6, since |x_n| = 1/n.
"""

import math

from mhb.figlib import FULL, figure

N = 40


def xn(n):
    return (math.cos(n) / n, math.sin(n) / n)


def hull(pts):
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def inside(poly, p):
    n = len(poly)
    return all((poly[(i + 1) % n][0] - poly[i][0]) * (p[1] - poly[i][1])
               - (poly[(i + 1) % n][1] - poly[i][1]) * (p[0] - poly[i][0]) >= -1e-12 for i in range(n))


KS = (1, 3, 6)
H = {k: hull([xn(n) for n in range(k, N + 1)]) for k in KS}
assert all(inside(H[1], p) for p in H[3]) and all(inside(H[3], p) for p in H[6])
for k in KS:
    assert all(inside(H[k], xn(n)) for n in range(N + 1, 4001))
    assert inside(H[k], (0.0, 0.0))
R = 0.2
assert all(math.hypot(*xn(n)) < R for n in range(6, 4001))
ALT = ("Dots of a sequence that winds round the origin and comes closer to it, the first dot at the upper right. "
       "Three nested convex regions, tinted darker inward, are the hulls of the tails that start at the first, third "
       "and sixth dot. A small dashed circle round the origin holds the innermost tail.")


@figure("g1-fil-tails", size=(FULL * 0.85, 2.6), alt=ALT)
def tails(c):
    for k, kk in zip(KS, (0.88, 0.76, 0.6)):
        c.region(H[k], color="accent", k=kk, edge="accent")
    c.circle((0, 0), R, color="ink", width=0.5, dash="dashed")
    for n in range(1, N + 1):
        c.point(xn(n), r=1.3 if n < 10 else 0.8)
    for n, pos in ((1, "right"), (2, "above"), (3, "left"), (6, "right")):
        c.label(xn(n), f"x_{n}", pos=pos, size="scriptsize", gap=3, halo=n == 6)
    c.label((0.29, 0.77), "T_1", pos="center", size="footnotesize", color="accent")
    c.label((-0.22, -0.06), "T_3", pos="center", size="footnotesize", color="accent")
    c.segment((0.12, 0.06), (0.3, 0.12), color="muted", width=0.4)
    c.label((0.3, 0.12), "T_6", pos="right", size="footnotesize", color="accent", gap=2)
