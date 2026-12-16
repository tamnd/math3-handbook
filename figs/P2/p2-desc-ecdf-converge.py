"""P2, Chapter 1, fig:desc-ecdf-converge (04-desc-ecdf.md). Empirical distribution functions of normal samples.

Three panels draw F_n for simulated standard normal samples of size 10, 100 and 1000 (numpy default_rng, seed 0,
one generator for the three samples in this order), with the curve Phi dashed. A vertical segment marks where the
distance D_n = sup |F_n - Phi| is reached. The program computes D_n, which is about 0.15, 0.06 and 0.03.
"""

from statistics import NormalDist

import numpy as np

from mhb.figlib import FULL, figure, style

PHI = NormalDist().cdf
RNG = np.random.default_rng(0)
SAMPLES = [np.sort(RNG.standard_normal(n)) for n in (10, 100, 1000)]


def distance(s):
    """D_n and the place where it is reached: (D, x, F_n just before or at x, Phi(x))."""
    n = len(s)
    best = (0.0, 0.0, 0.0, 0.0)
    for i, x in enumerate(s):
        f = PHI(float(x))
        for level in (i / n, (i + 1) / n):
            if abs(level - f) > best[0]:
                best = (abs(level - f), float(x), level, f)
    return best


D = [distance(s) for s in SAMPLES]
assert [round(d[0], 2) for d in D] == [0.15, 0.06, 0.03]

ALT = ("Three panels over x from -3 to 3. Each has a dashed S-shaped normal distribution function and a step "
       "function: 10 steps in the first, 100 in the second, 1000 in the third, each closer to the curve. A short "
       "vertical segment marks the largest gap, about 0.15, 0.06 and 0.03.")


@figure("p2-desc-ecdf-converge", size=(FULL, 1.6), panels=3, share=False, aspect="auto", alt=ALT)
def converge(a, b, c):
    for p, s, d in zip((a, b, c), SAMPLES, D):
        n = len(s)
        p.axes(-3, 3, 0, 1, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0),
               zero="", over=0.15)
        p.function(PHI, -3, 3, color="ink", width=style.VECTOR, dash="dashed")
        pts = [(-3.0, 0.0)]
        for i, x in enumerate(s):
            if -3 < x < 3:
                pts += [(float(x), i / n), (float(x), (i + 1) / n)]
        pts.append((3.0, float((s < 3).mean())))
        p.curve(pts, color="accent", width=style.CURVE if n < 1000 else style.VECTOR)
        p.segment((d[1], d[2]), (d[1], d[3]), color="ink", width=style.CURVE)
        p.caption = rf"$n = {n}$, $D_n = {d[0]:.2f}$"
