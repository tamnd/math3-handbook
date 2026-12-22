"""D4, Chapter 11, fig:drnd-pessimistic. alg:drnd-balance on 8 random subsets of 16 points.

The sets are S_i = [x for x in range(16) if rng.random() < 0.8] for i = 1, ..., 8, with rng = random.Random(2026),
and t = sqrt(2 n ln(2m)) = sqrt(32 ln 16). The program runs alg:drnd-balance with lambda = t/n: point j gets -1 if
the sum of (cosh lambda)^(r_i - 1) sinh(lambda a_i) over the sets through j is positive, and +1 if not. It computes the
estimator U_j of eq:drnd-balance-estimator after each step, and the exact conditional probability of the bad event,
some |chi(S_i)| >= t, by running over all 2^16 colorings. The program checks that U never increases, that the exact
probability is at most U, the values that the caption gives, and that every final sum lies in [-2, 2].
"""

import random
from itertools import product
from math import cosh, exp, log, sinh, sqrt

from mhb.figlib import FULL, figure, style

N, M = 16, 8
_rng = random.Random(2026)
SETS = [[x for x in range(N) if _rng.random() < 0.8] for _ in range(M)]
T = sqrt(2 * N * log(2 * M))
LAM = T / N

COLORINGS = list(product((1, -1), repeat=N))
BAD = [any(abs(sum(c[x] for x in s)) >= T for s in SETS) for c in COLORINGS]


def estimator(chi):
    j = len(chi)
    total = 0.0
    for s in SETS:
        a = sum(chi[x] for x in s if x < j)
        r = sum(1 for x in s if x >= j)
        total += 2 * exp(-LAM * T) * cosh(LAM * a) * cosh(LAM) ** r
    return total


def exact(chi):
    j = len(chi)
    block = 2 ** (N - j)
    start = sum((0 if c == 1 else 1) << (N - 1 - i) for i, c in enumerate(chi))
    return sum(BAD[start:start + block]) / block


chi = []
U, P = [estimator(chi)], [exact(chi)]
for j in range(N):
    s = sum(cosh(LAM) ** (sum(1 for x in st if x > j)) * sinh(LAM * sum(chi[x] for x in st if x < j))
            for st in SETS if j in st)
    chi.append(-1 if s > 0 else 1)
    U.append(estimator(chi))
    P.append(exact(chi))
SUMS = [sum(chi[x] for x in s) for s in SETS]

assert [len(s) for s in SETS] == [15, 10, 15, 13, 12, 13, 10, 14]
assert round(T, 2) == 9.42 and U[0] < 1
assert all(b <= a + 1e-12 for a, b in zip(U, U[1:])) and all(p <= u for p, u in zip(P, U))
assert (round(U[0], 2), round(U[-1], 3), round(P[0], 3)) == (0.53, 0.086, 0.023), (U[0], U[-1], P[0])
assert P[7] > 0 and all(p == 0 for p in P[8:])
assert max(abs(x) for x in SUMS) == 2

ALT = ("Two panels. (a) Two lines against the number j of fixed signs, from 0 to 16. The estimator U_j falls from "
       "about 0.53 to about 0.09 and never rises. The exact probability of the bad event lies below it, starts near "
       "0.02 and is 0 from j = 8 on. (b) Eight bars for the final sums of the eight sets, each between -2 and 2, "
       "with dashed lines at plus and minus 9.42.")


@figure("d4-drnd-pessimistic", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def pessimistic(a, b):
    # y is 20 times the value, so that the two axes have units of one size
    a.axes(0, 16.5, 0, 11.5, xlabel="j", ylabel="", xticks=[0, 4, 8, 12, 16], yticks=[0, 4, 8],
           yticklabels=["0", "0.2", "0.4"])
    a.polyline([(j, 20 * u) for j, u in enumerate(U)], color="series1", width=style.CURVE)
    a.polyline([(j, 20 * p) for j, p in enumerate(P)], color="series2", width=style.CURVE, dash="dashed")
    a.label((4, 20 * U[4]), "U_j", pos="above right", size="footnotesize", color="series1")
    a.label((2, 20 * P[2]), r"\mathbb{P}(B \mid \cdot)", pos="above right", size="footnotesize", color="series2")
    a.caption = "the estimator"
    b.axes(0, 9, -10.5, 10.5, xlabel="i", ylabel="", xticks=(), yticks=[-8, -4, 0, 4, 8], zero="")
    for y in (T, -T):
        b.segment((0, y), (9, y), color="muted", dash="dashed", width=0.6)
    b.label((9, T), "t", pos="right", size="footnotesize", color="muted")
    b.label((9, -T), "-t", pos="right", size="footnotesize", color="muted")
    for i, v in enumerate(SUMS, start=1):
        b.label((i, 0), str(i), pos="above" if v < 0 else "below", size="footnotesize", gap=2.6)
        if v != 0:
            b.region([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, v), (i - 0.3, v)], color="series1", k=0.5,
                     edge="series1", width=0.4)
        else:
            b.segment((i - 0.3, 0), (i + 0.3, 0), color="series1", width=1.2)
    b.caption = "the final sums"
