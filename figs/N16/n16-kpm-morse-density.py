"""N16, Chapter 7, fig:kpm-morse-density. The densities prod_{j<n} 2 sin^2(pi 2^j x) for n = 3, 6, 9.

The program asserts that each has the mass 1, that it is |sum s_k e^(-2 pi i k x)|^2 / 2^n for the Thue-Morse sequence,
and that its value at 1/3 is (3/2)^n.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

CASES = (3, 6, 9)
K = 3072


def density(n, x):
    w = 1.0
    for j in range(n):
        w *= 2 * math.sin(math.pi * (1 << j) * x) ** 2
    return w


VALUES = {n: [density(n, j / K) for j in range(K + 1)] for n in CASES}
for n in CASES:
    assert abs(sum(VALUES[n][:K]) / K - 1) < 1e-9
    assert abs(VALUES[n][K // 3] - 1.5 ** n) < 1e-6
    for x in (0.1, 0.37, 0.8):
        z = sum((-1) ** bin(k).count("1") * cmath.exp(-2j * math.pi * k * x) for k in range(1 << n))
        assert abs(abs(z) ** 2 / (1 << n) - density(n, x)) < 1e-7

ALT = ("Three graphs over the interval from 0 to 1, symmetric about the middle. For n = 3 there are four hills, the "
       "two in the middle of the height 3.8. For n = 6 there are narrow peaks up to 12, the highest near 1/3 and "
       "2/3. For n = 9 there are many very thin peaks up to 42, with almost empty gaps between groups of them.")


@figure("n16-kpm-morse-density", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def morse(a, b, c):
    for p, n, ticks, step in zip((a, b, c), CASES, ((2, 4), (5, 10), (20, 40)), (24, 8, 1)):
        v = VALUES[n]
        top = max(v)
        p.axes(0, 1.04, 0, max(top, ticks[-1]) * 1.08, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1],
               xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticks=list(ticks), yticklabels=[str(t) for t in ticks],
               origin=(0, 0), zero="0", over=0.0)
        run = [(j / K, v[j]) for j in range(0, K + 1, step)]
        p.polygon(run, fill=tint("accent", 0.6), color=None)
        low = [i for i in range(1, len(run) - 1) if run[i - 1][1] >= run[i][1] < run[i + 1][1]]
        for i, k in zip([0] + low, low + [len(run) - 1]):  # cut at the lowest points, so that no corner goes below the axis
            p.polyline(run[i:k + 1], color="accent", width=0.9 if n < 9 else 0.35)
        p.label((0.5, max(top, ticks[-1]) * 1.02), f"n = {n}", pos="center", size="footnotesize")
