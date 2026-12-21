"""D4, Chapter 3, fig:smm-paley. The Paley-Zygmund bound against theta.

The method: panel (a) takes the number F of fixed points of a uniform random permutation of 10 points. The program
finds its law exactly, P(F = j) = C(10, j) D(10 - j) / 10!, with D(m) the number of derangements of m points from the
recurrence D(m) = (m - 1)(D(m - 1) + D(m - 2)). It checks E F = 1 and E F^2 = 2 in exact fractions, and draws
P(F > theta E F) and the bound (1 - theta)^2 (E F)^2 / E F^2 = (1 - theta)^2 / 2 for theta in [0, 1). Panel (b) does
the same for X with the binomial law B(20, 1/2), where E X = 10 and E X^2 = 105, so the bound is
(1 - theta)^2 100 / 105. The program checks that each true value is at least the bound at 200 values of theta.
"""

from fractions import Fraction
from math import comb, factorial

from mhb.figlib import FULL, figure

D = [1, 0]
for m in range(2, 11):
    D.append((m - 1) * (D[-1] + D[-2]))
LAWF = {j: Fraction(comb(10, j) * D[10 - j], factorial(10)) for j in range(11)}
assert sum(LAWF.values()) == 1
EF = sum(j * q for j, q in LAWF.items())
EF2 = sum(j * j * q for j, q in LAWF.items())
assert EF == 1 and EF2 == 2 and D[10] == 1334961
LAWX = {j: Fraction(comb(20, j), 2 ** 20) for j in range(21)}
EX = sum(j * q for j, q in LAWX.items())
EX2 = sum(j * j * q for j, q in LAWX.items())
assert EX == 10 and EX2 == 105

THETAS = [i / 200 for i in range(200)]


def tail(law, mean, t):
    return float(sum(q for j, q in law.items() if j > t * mean))


CASES = []
for law, m, m2 in ((LAWF, EF, EF2), (LAWX, EX, EX2)):
    true = [(t, tail(law, m, t)) for t in THETAS]
    bound = [(t, (1 - t) ** 2 * float(m * m / m2)) for t in THETAS]
    assert all(a[1] >= b[1] for a, b in zip(true, bound))
    CASES.append((true, bound, float(m * m / m2)))
assert abs(CASES[0][0][0][1] - 0.6321) < 1e-4 and abs(CASES[1][0][-1][1] - 0.5881) < 1e-4 and CASES[1][0][0][1] > 0.9999

ALT = ("Two plots against theta from 0 to 1. (a) For the fixed points of a random permutation of 10 points, the true "
       "probability that F > theta E F is the flat line 0.632, and the bound (1 - theta)^2 / 2 falls from 0.5 to 0 "
       "below it. (b) For the binomial law B(20, 1/2), the true probability that X > 10 theta is a staircase that "
       "falls from 1 at theta = 0 to 0.588 near theta = 1, and the bound (1 - theta)^2 times 100/105 falls from 0.95 "
       "to 0 below it.")


def steps(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if p[1] != out[-1][1]:
            out.append((p[0], out[-1][1]))
        out.append(p)
    return out


@figure("d4-smm-paley", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def paley(a, b):
    for cv, (true, bound, r), cap in zip((a, b), CASES, ("fixed points, $n = 10$", "binomial $B(20, 1/2)$")):
        cv.axes(0, 1, 0, 1, xlabel=r"\theta", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1])
        cv.polyline(steps(true), color="series1", width=1.2)
        cv.curve(bound, color="series2", dash="dashed")
        cv.label(bound[20], r"(1 - \theta)^2 \cdot %s" % ("1/2" if r == 0.5 else "100/105"), pos="above right",
                 size="footnotesize", color="series2")
        cv.caption = cap
