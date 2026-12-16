"""P2, Chapter 8, fig:perm-signed-rank-null (03-perm-signed-rank.md). The exact null law of W+ for n = 10.

The law comes from the product (1 + z)(1 + z^2)...(1 + z^10) / 2^10 of thm:perm-signed-rank-null, expanded by the
recursion of alg:perm-signed-rank-null. The curve is the normal density with the mean n(n+1)/4 = 27.5 and the
variance n(n+1)(2n+1)/24 = 96.25. The program checks the total 1, the symmetry, the mean and the variance, and the
counts 25 and 43 of the sign patterns with W+ <= 8 and W+ <= 10.
"""

import math

from mhb.figlib import FULL, figure, style

N = 10
C = [1] + [0] * (N * (N + 1) // 2)
for k in range(1, N + 1):
    C = [C[w] + (C[w - k] if w >= k else 0) for w in range(len(C))]
P = [c / 2 ** N for c in C]
MU = N * (N + 1) / 4
VAR = N * (N + 1) * (2 * N + 1) / 24
assert sum(C) == 2 ** N and C == C[::-1]
assert abs(sum(w * p for w, p in enumerate(P)) - MU) < 1e-12
assert abs(sum((w - MU) ** 2 * p for w, p in enumerate(P)) - VAR) < 1e-9
assert sum(C[:9]) == 25 and sum(C[:11]) == 43

ALT = ("A bar chart of the probabilities of W plus from 0 to 55, symmetric about 27.5, rising from almost 0 at the "
       "ends to about 0.04 in the middle. A smooth bell curve, the normal density with mean 27.5, follows the tops "
       "of the bars closely.")


def phi(x):
    return math.exp(-(x - MU) ** 2 / (2 * VAR)) / math.sqrt(2 * math.pi * VAR)


@figure("p2-perm-signed-rank-null", size=(FULL, 1.9), aspect="auto", alt=ALT)
def law(a):
    a.axes(-1, 56, 0, 46, xlabel="w", ylabel="", xticks=[0, 10, 20, 30, 40, 50], yticks=[10, 20, 30, 40],
           yticklabels=["0.01", "0.02", "0.03", "0.04"], origin=(-1, 0), zero="", over=1.2)
    for w, p in enumerate(P):
        p = 1000 * p
        a.region([(w - 0.4, 0), (w + 0.4, 0), (w + 0.4, p), (w - 0.4, p)], color="accent", k=0.7, edge="accent",
                 width=style.CTRL)
    a.function(lambda x: 1000 * phi(x), -1, 56, color="ink", width=style.VECTOR)
