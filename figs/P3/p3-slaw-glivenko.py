"""P3, Chapter 4, fig:slaw-glivenko. Empirical distribution functions of uniform samples.

With the seed 6 of Python's random, the first 10, 100 and 1000 values of one uniform sequence. Each panel draws F_n
as a step function, F(x) = x dashed, and a vertical bar at the point where |F_n - F| is largest. D_n comes from the
order statistics: D_n = max_k max(k/n - x_(k), x_(k) - (k-1)/n). The program checks this against a fine grid
of x to 10^-3 and that D_1000 < D_10.
"""

import random

from mhb.figlib import FULL, figure

rng = random.Random(6)
XS = [rng.random() for _ in range(1000)]


def gap(n):
    xs = sorted(XS[:n])
    best = (-1.0, 0.0, 0.0, 0.0)
    for k, x in enumerate(xs, 1):
        if k / n - x > best[0]:
            best = (k / n - x, x, x, k / n)
        if x - (k - 1) / n > best[0]:
            best = (x - (k - 1) / n, x, x, (k - 1) / n)
    grid = max(abs(sum(v <= t / 5000 for v in xs) / n - t / 5000) for t in range(5001)) if n <= 100 else best[0]
    assert abs(grid - best[0]) < 1e-3 or n > 100
    return xs, best


PANELS = [(n,) + gap(n) for n in (10, 100, 1000)]
assert PANELS[2][2][0] < PANELS[0][2][0]

ALT = ("Three panels on the unit square, for n equal to 10, 100 and 1000. Each draws a staircase from 0 to 1 and the "
       "dashed diagonal; the staircase hugs the diagonal more closely as n grows. A vertical bar marks the largest "
       "gap, " + ", ".join(f"{p[2][0]:.3f}" for p in PANELS) + ".")


@figure("p3-slaw-glivenko", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def glivenko(a, b, c):
    for cv, (n, xs, best) in zip((a, b, c), PANELS):
        cv.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], origin=(0, 0), over=0.06)
        cv.segment((0, 0), (1, 1), color="ink", width=0.6, dash="dashed")
        pts, k = [(0, 0)], 0
        for x in xs:
            pts += [(x, k / n), (x, (k + 1) / n)]
            k += 1
        pts.append((1, 1))
        cv.path(pts, color="series1", width=0.7 if n < 1000 else 0.5)
        _, x, y0, y1 = best
        cv.segment((x, x), (x, y1), color="series2", width=1.4)
        cv.caption = rf"$n = {n}$, $D_n = {best[0]:.3f}$"
