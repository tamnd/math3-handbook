"""D2, Chapter 2, fig:lgv-two-paths. Pairs of paths for C(n, k)^2 - C(n, k - 1) C(n, k + 1), with n = 6 and k = 3.

The sources are A1 = (0, 1) and A2 = (1, 0), the sinks B1 = (k, n - k + 1) and B2 = (k + 1, n - k). A path from A_i to
B_j has n steps, so the path matrix is ((C(6, 3), C(6, 4)), (C(6, 2), C(6, 3))) = ((20, 15), (15, 20)) and its
determinant is 175. Left: the pair N^3 E^3 from A1 and E^3 N^3 from A2, which do not meet; the proof of the positivity
uses it. Right: a pair from A1 to B2 and from A2 to B1, which must meet. The method: the program counts all pairs of
paths from A1 to B1 and A2 to B2 that share no point and checks the count 175 = 400 - 225, checks that the left pair
does not meet, and checks that every pair of paths A1 -> B2, A2 -> B1 meets.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, style

N, K = 6, 3
A1, A2, B1, B2 = (0, 1), (1, 0), (K, N - K + 1), (K + 1, N - K)


def paths(s, t):
    if s == t:
        return [[s]]
    out = []
    for d in ((1, 0), (0, 1)):
        q = (s[0] + d[0], s[1] + d[1])
        if q[0] <= t[0] and q[1] <= t[1]:
            out += [[s] + p for p in paths(q, t)]
    return out


GOOD = sum(not set(p) & set(q) for p, q in product(paths(A1, B1), paths(A2, B2)))
assert GOOD == comb(N, K) ** 2 - comb(N, K - 1) * comb(N, K + 1) == 175
assert all(set(p) & set(q) for p, q in product(paths(A1, B2), paths(A2, B1)))
LEFT1 = [(0, 1 + i) for i in range(N - K + 1)] + [(i, N - K + 1) for i in range(1, K + 1)]
LEFT2 = [(1 + i, 0) for i in range(K + 1)] + [(K + 1, i) for i in range(1, N - K + 1)]
assert LEFT1[-1] == B1 and LEFT2[-1] == B2 and not set(LEFT1) & set(LEFT2)
CROSS1 = [(0, 1), (1, 1), (1, 2), (2, 2), (3, 2), (3, 3), (4, 3)]
CROSS2 = [(1, 0), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 4)]
assert CROSS1 in paths(A1, B2) and CROSS2 in paths(A2, B1)
MEET = [p for p in CROSS1 if p in CROSS2]
assert MEET == [(2, 2)]

ALT = ("Two panels with a square grid and the points A1, A2, B1, B2. Left: a path from A1 that goes up and then right "
       "to B1, and a path from A2 that goes right and then up to B2; they do not touch. Right: a path from A1 to B2 "
       "and a path from A2 to B1; they cross, and the crossing point is marked.")


def panel(c, x0, p, q, meet):
    c.grid(x0 - 0.5, x0 + 4.5, -0.5, 4.5, step=1.0, color="light")
    c.polyline([(x0 + x, y) for x, y in p], color="series1", width=style.CURVE)
    c.polyline([(x0 + x, y) for x, y in q], color="series2", width=style.CURVE, dash="dashed")
    for pt, name, pos in ((A1, "A_1", "left"), (A2, "A_2", "below"), (B1, "B_1", "above"), (B2, "B_2", "right")):
        c.point((x0 + pt[0], pt[1]), name, pos=pos, r=2.2)
    for m in meet:
        c.circle((x0 + m[0], m[1]), 0.22, color="ink", width=style.CTRL)


@figure("d2-lgv-two-paths", size=(FULL, 1.7), alt=ALT)
def two_paths(c):
    panel(c, 0, LEFT1, LEFT2, [])
    panel(c, 6.5, CROSS1, CROSS2, MEET)
