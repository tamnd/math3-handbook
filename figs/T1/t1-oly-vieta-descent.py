"""T1, Chapter 12, fig:oly-vieta-descent. Vieta jumps down the solutions of x^2 - kxy + y^2 = k for k = 4 and 9.

For k = m^2 the solutions in non-negative integers come from the sequence x_0 = 0, x_1 = m, x_(i+1) = k x_i -
x_(i-1): they are the pairs (x_i, x_(i+1)) and (x_(i+1), x_i). A jump replaces the larger entry by the other root of
the quadratic, so the path from a large solution alternates between a horizontal and a vertical step and goes down
to (m, m^3) or (m^3, m), whose next jump gives a 0. The figure draws these paths for k = 4 and k = 9 on logarithmic
scales, from entries near 10^4, with the diagonal x = y between the steps. The program searches all pairs 1 <= x <=
y <= 3000 with xy + 1 dividing x^2 + y^2 and checks that each is on one of the chains, with k a square, which is the
statement of IMO 1988, Problem 6.
"""

import math

from mhb.figlib import FULL, figure

LIMIT = 10 ** 5


def chain(m):
    k, xs = m * m, [0, m]
    while xs[-1] < LIMIT:
        xs.append(k * xs[-1] - xs[-2])
    return [(x, y) for x, y in zip(xs, xs[1:]) if x > 0 and y < LIMIT]


CH = {m: chain(m) for m in (2, 3, 4, 5)}
found = set()
for y in range(1, 3001):
    for x in range(1, y + 1):
        if (x * x + y * y) % (x * y + 1) == 0:
            k = (x * x + y * y) // (x * y + 1)
            m = math.isqrt(k)
            assert m * m == k
            found.add((x, y, k))
ALL = {m: chain(m) for m in range(2, 60)}
assert all((x, y) == (1, 1) or (x, y) in ALL[math.isqrt(k)] for x, y, k in found)
assert CH[2][:3] == [(2, 8), (8, 30), (30, 112)]

ALT = ("Logarithmic axes from 1 to 100000 with the diagonal x = y. Two staircases descend from the upper right "
       "toward the lower left, crossing the diagonal at each step: for k = 4 from (21728, 5822) down to (8, 2), and "
       "for k = 9 from (18957, 2133) through (240, 2133) and (240, 27) to (3, 27). "
       "Each staircase alternates horizontal and vertical "
       "jumps.")


def stairs(m):
    k, xs = m * m, [0, m]
    while xs[-1] < 10000:
        xs.append(k * xs[-1] - xs[-2])
    n = len(xs) - 1
    pts = [(xs[n], xs[n - 1])]
    for j in range(n - 1, 1, -1):
        x, y = pts[-1]
        pts.append((xs[j - 1], y) if x > y else (x, xs[j - 1]))
    return pts


S = {m: stairs(m) for m in (2, 3)}
assert all(x * x - m * m * x * y + y * y == m * m for m in S for x, y in S[m])
assert S[2][-1] == (8, 2) and S[3][-1] == (3, 27)


@figure("t1-oly-vieta-descent", size=(FULL * 0.55, FULL * 0.55), alt=ALT)
def plot(c):
    L = math.log10
    c.axes(0, 5, 0, 5, xlabel=r"\log_{10} x", ylabel=r"\log_{10} y", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[1, 2, 3, 4, 5], over=0.3)
    c.segment((0, 0), (5, 5), color="muted", width=0.4, dash="dashed")
    for m, col in ((2, "series1"), (3, "series2")):
        pts = [(L(x), L(y)) for x, y in S[m]]
        for p, q in zip(pts, pts[1:]):
            c.arrow(p, q, color=col, width=0.6)
        for p in pts:
            c.point(p, color=col, r=1.2)
        x, y = S[m][-1]
        c.label(pts[-1], f"({x}, {y})", pos="left" if m == 2 else "below", size="tiny", math=False, color=col)
        c.label(pts[0], f"k = {m * m}", pos="below", size="scriptsize", math=False, color=col)
