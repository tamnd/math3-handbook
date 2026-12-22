"""D4, Chapter 11, fig:drnd-maxsat. The fraction of clauses that alg:drnd-max-sat satisfies in random 3-SAT formulas.

For r = 1, ..., 10 the program draws 20 formulas with n = 50 variables and m = 50r clauses, all from
random.Random(2026) in this order. Each clause takes 3 different variables by rng.sample(range(1, 51), 3), and then
negates each of them, in order, when rng.random() < 1/2. The method sets x1, ..., x50 in order; it sets a variable
true when that does not lower the conditional mean of the number of satisfied clauses, as MaxSat in
examples/D4/derandom does. The dots are the mean fraction of the 20 formulas and the bars run from the least to the
largest. The program checks that all 200 fractions are above 7/8 and the least fraction 0.924 at m = 500.
"""

import random
from fractions import Fraction

from mhb.figlib import FULL, figure, style

N, RUNS = 50, 20


def method(clauses):
    val = {}
    for v in range(1, N + 1):
        gain = Fraction(0)
        for c in clauses:
            sign = next((1 if l > 0 else -1 for l in c if abs(l) == v), 0)
            if sign == 0 or any(abs(l) < v and (l > 0) == val[abs(l)] for l in c):
                continue
            free = sum(1 for l in c if abs(l) > v)
            gain += sign * Fraction(1, 2 ** free)
        val[v] = gain >= 0
    return sum(1 for c in clauses if any((l > 0) == val[abs(l)] for l in c))


rng = random.Random(2026)
MS, MEAN, LEAST, MOST = [], [], [], []
for r in range(1, 11):
    m = 50 * r
    fr = []
    for _ in range(RUNS):
        clauses = []
        for _ in range(m):
            vs = rng.sample(range(1, N + 1), 3)
            clauses.append([v if rng.random() < 0.5 else -v for v in vs])
        fr.append(Fraction(method(clauses), m))
    MS.append(m)
    MEAN.append(float(sum(fr) / RUNS))
    LEAST.append(float(min(fr)))
    MOST.append(float(max(fr)))

assert min(LEAST) > 7 / 8
assert min(LEAST) == LEAST[-1] == 0.924, LEAST
assert [round(x, 4) for x in MEAN] == [0.999, 0.995, 0.9907, 0.9778, 0.9714, 0.9632, 0.9574, 0.9544, 0.9517,
                                       0.9441], MEAN

ALT = ("A plot of the fraction of satisfied clauses against the number m of clauses, from 50 to 500. Ten dots with "
       "vertical bars fall slowly from about 1 at m = 50 to about 0.94 at m = 500. A dashed horizontal line at 7/8 "
       "lies below all the bars; the lowest bar end is 0.924, at m = 500.")


@figure("d4-drnd-maxsat", size=(FULL, 2.2), aspect="auto", alt=ALT)
def maxsat(c):
    # x is m / 50 and y is 100 times the fraction, so that the axes have units of one size
    c.axes(0, 10.4, 85, 100.5, xlabel="m", ylabel="", xticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["0", "100", "200", "300", "400", "500"], yticks=[85, 87.5, 90, 95, 100],
           yticklabels=["0.85", r"\tfrac78", "0.90", "0.95", "1"], origin=(0, 85), zero="")
    c.segment((0, 87.5), (10.4, 87.5), color="muted", dash="dashed", width=0.6)
    for m, a, lo, hi in zip(MS, MEAN, LEAST, MOST):
        c.segment((m / 50, 100 * lo), (m / 50, 100 * hi), color="accent", width=style.VECTOR)
        c.point((m / 50, 100 * a), color="accent", r=2.0)
