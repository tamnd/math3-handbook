"""T8, Chapter 3, fig:dliu-beukers. Level curves of the integrand w^n/(1-xy) on the unit square for n = 1 and n = 5.

With x = v e^s and y = v e^(-s) the integrand falls when |s| grows, so each level curve is found by bisection in s. The
program checks the least upper bound 1/4 for n = 1, which belongs to the corner (1, 1), and the maximum of w at (g, g).
"""

from math import exp, log, sqrt

from mhb.figlib import FULL, figure, tint

G = (sqrt(5) - 1) / 2
LEVELS = (0.2, 0.4, 0.6, 0.8)


def w(x, y):
    return x * (1 - x) * y * (1 - y) / (1 - x * y)


def integrand(n, v, s):
    x, y = v * exp(s), v * exp(-s)
    return w(x, y) ** n / (1 - v * v)


GRID = [i / 2000 for i in range(1, 2000)]
TOP = {n: max(integrand(n, v, 0.0) for v in GRID) for n in (1, 5)}
assert 0.2495 < TOP[1] < 0.25 and integrand(1, GRID[-1], 0.0) == TOP[1]
TOP[1] = 0.25
assert abs(w(G, G) - G**5) < 1e-12 and max(w(a / 200, b / 200) for a in range(1, 200) for b in range(1, 200)) <= G**5
assert max(range(1, 2000), key=lambda i: integrand(5, i / 2000, 0.0)) / 2000 < 0.67


def curve(n, level):
    """The points of the level curve with x >= y, from the least to the largest v."""
    c, out = level * TOP[n], []
    for v in GRID[::4] + [1 - 1e-6] * (n == 1):
        if integrand(n, v, 0.0) < c:
            continue
        lo, hi = 0.0, -log(v)
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if integrand(n, v, mid) >= c else (lo, mid)
        out.append((v * exp(lo), v * exp(-lo)))
        assert abs(integrand(n, v, lo) - c) < 1e-6
    return out


ALT = ("Two unit squares with level curves of the integrand. For n = 1 the curves are long loops along the diagonal that all "
       "end in the corner (1, 1). For n = 5 they are small loops around a point on the diagonal near 0.62, which is marked.")


@figure("t8-dliu-beukers", size=(FULL, 2.6), panels=2, aspect="equal", alt=ALT)
def plot(a, b):
    for c, n in ((a, 1), (b, 5)):
        c.view(-0.12, 1.08, -0.24, 1.06)
        for k, level in enumerate(LEVELS):
            half = curve(n, level)
            loop = half + [(y, x) for x, y in reversed(half)]
            c.path(loop, closed=True, color="series1", width=0.7, fill=tint("series1", 0.88 - 0.14 * k))
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.7)
        c.point((G, G), color="series2")
        for t in (0, 1):
            c.label((t, 0), str(t), pos="below", size="scriptsize")
        c.label((0, 1), "1", pos="left", size="scriptsize")
        c.label((G, 0), "v_0", pos="below", size="scriptsize")
        c.segment((G, 0), (G, 0.02), width=0.6)
        c.label((0.5, -0.12), f"n={n}", pos="below", size="small")
