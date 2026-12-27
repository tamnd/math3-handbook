"""N23, Chapter 7, fig:hygf-landen. The arithmetic-geometric mean of 1 and 1/sqrt(2), and the moduli k_n on the graph of K.

k_n = sqrt(1 - (b_n/a_n)^2) and K(k_n) = pi a_n/(2 M). The program compares this with the integral for K.
"""

import math

from mhb.figlib import FULL, figure

AB = [(1.0, math.sqrt(0.5))]
for _ in range(6):
    _a, _b = AB[-1]
    AB.append(((_a + _b) / 2, math.sqrt(_a * _b)))
M = AB[-1][0]
assert abs(M - 0.8472130848) < 1e-10


def ell(k, n=400):
    """K(k) by the midpoint rule for the integral over [0, pi/2], for k <= 0.96."""
    return math.pi / 2 * sum(1 / math.sqrt(1 - (k * math.sin((j + 0.5) * math.pi / (2 * n))) ** 2) for j in range(n)) / n


KN = [math.sqrt(1 - (b / a) ** 2) for a, b in AB[:3]]
assert abs(KN[1] - (1 - AB[0][1]) / (1 + AB[0][1])) < 1e-12 and abs(KN[2] - 0.00747) < 1e-5
for _k, (_a, _) in zip(KN, AB):
    assert abs(ell(_k) - math.pi * _a / (2 * M)) < 1e-12

ALT = ("Left: over the numbers 0 to 3 the upper dots go down from 1 to 0.847 and the lower dots go up from 0.707 to 0.847. "
       "From 2 on the two dots cannot be told apart. Right: the graph of K, which goes up from 1.57 at 0. Three dots on it "
       "are marked k_0 at 0.707, k_1 at 0.172 and k_2 close to 0.")


@figure("n23-hygf-landen", size=(FULL, 2.4), aspect="auto", alt=ALT, panels=2, share=False)
def landen(left, right):
    left.axes(0, 3.2, 0.68, 1.0, xlabel="n", ylabel="", xticks=[0, 1, 2, 3], yticks=[0.7, 0.8, 0.9, 1], over=0.02, zero="",
              origin=(-0.25, 0.68))
    left.segment((-0.25, M), (3.2, M), color="muted", width=0.5, dash="dashed")
    for i, col in ((0, "series1"), (1, "series2")):
        left.path([(n, AB[n][i]) for n in range(4)], color=col, width=0.6)
        for n in range(4):
            left.point((n, AB[n][i]), color=col)
    left.label((0.45, 0.94), "a_n", pos="above right", size="small", color="series1")
    left.label((0.45, 0.76), "b_n", pos="below right", size="small", color="series2")
    left.label((3.2, M), r"M", pos="above left", size="footnotesize", gap=4)
    right.axes(0, 1, 1.4, 2.8, xlabel="k", ylabel="", xticks=[0, 0.5, 1], yticks=[1.5, 2, 2.5], over=0.04, zero="",
               origin=(0, 1.4))
    right.segment((1, 1.4), (1, 2.8), color="muted", width=0.5, dash="dashed")
    right.function(ell, 0, 0.955, color="series3", width=1.3)
    for n, pos in ((0, "above left"), (1, "above"), (2, "above right")):
        right.segment((KN[n], 1.4), (KN[n], ell(KN[n])), color="muted", width=0.5, dash="dashed")
        right.point((KN[n], ell(KN[n])), f"k_{n}", pos=pos, color="series1", size="small")
