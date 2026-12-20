"""D4, Chapter 1, fig:fmm-ramsey. The first moment lower bound for the diagonal Ramsey numbers.

For k = 3, ..., 20 the program finds, in exact integer arithmetic, the largest n with C(n, k) 2^(1 - C(k, 2)) < 1;
then a 2-coloring of K_n with no monochromatic K_k exists and R(k, k) > n. The dots plot log2 of this n. The lines
are the bound k 2^(k/2) / (e sqrt 2) of prop:fmm-ramsey-sharper, the cruder bound 2^(k/2), and the upper bound
C(2k - 2, k - 1) from the recursion of D1. Hollow dots mark R(3, 3) - 1 = 5 and R(4, 4) - 1 = 17, and the ends of
42 <= R(5, 5) - 1 <= 45. The upper bound is drawn up to 2^20. The program checks the first values 3, 6, 11, 17, 27 of n, that every dot lies on or above
the line of prop:fmm-ramsey-sharper and below the upper bound, and that n at k = 10 is 100.
"""

import math

from mhb.figlib import FULL, figure


def best(k):
    lim = 2 ** (math.comb(k, 2) - 1)
    n = k
    while math.comb(n + 1, k) < lim:
        n += 1
    return n


BEST = {k: best(k) for k in range(3, 21)}
assert [BEST[k] for k in range(3, 8)] == [3, 6, 11, 17, 27] and BEST[10] == 100


def sharp(k):
    return k * 2 ** (k / 2) / (math.e * math.sqrt(2))


for k, n in BEST.items():
    assert n >= math.floor(sharp(k)) and n < math.comb(2 * k - 2, k - 1)
L2 = math.log2

ALT = ("A plot against k from 3 to 20 on a logarithmic scale with base 2. Dots for the first moment bound rise "
       "along a line for k 2^(k/2) / (e sqrt 2), above a lower line for 2^(k/2). A steeper line above them is the "
       "upper bound C(2k - 2, k - 1). Hollow dots at k = 3, 4 and 5 mark the known values.")


@figure("d4-fmm-ramsey", size=(FULL, 2.6), panels=1, share=False, aspect="auto", alt=ALT)
def ramsey(a):
    a.axes(2, 20, 0, 10, xlabel="k", ylabel="", xticks=[3, 5, 10, 15, 20], yticks=[0, 5, 10],
           yticklabels=["$1$", "$2^{10}$", "$2^{20}$"], origin=(2, 0), zero="", over=0.5)
    up = [(k, L2(math.comb(2 * k - 2, k - 1)) / 2) for k in range(3, 21)]
    a.polyline([p for p in up if p[1] <= 10], color="series3", width=1.0)
    a.function(lambda k: L2(sharp(k)) / 2, 3, 20, color="series2", width=1.0)
    a.function(lambda k: k / 4, 3, 20, color="muted", width=0.8, dash="dashed")
    for k, n in BEST.items():
        a.point((k, L2(n) / 2), color="series1", r=1.7)
    for k, r in ((3, 5), (4, 17), (5, 42), (5, 45)):
        a.point((k, L2(r) / 2), hollow=True, r=2.6)
    top = max(k for k, y in up if y <= 10)
    a.label((top, up[top - 3][1]), r"\binom{2k-2}{k-1}", pos="right", size="footnotesize")
    a.label((20, L2(sharp(20)) / 2), r"\frac{k 2^{k/2}}{e\sqrt 2}", pos="right", size="footnotesize")
    a.label((20, 5), r"2^{k/2}", pos="right", size="footnotesize")
