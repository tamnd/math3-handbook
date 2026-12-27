"""P7, Chapter 6, fig:dlth-pearson-df. The exact distribution function of Pearson's statistic for two groups of 20 with the same
chance 0.4, from all 441 tables, and the distribution functions of chi-squared with 1 and 3 degrees of freedom. The program
computes the chances of the rejection at 5 percent with both laws.
"""

import math

from mhb.figlib import WIDE, figure

M, P = 20, 0.4


def chi1(x):
    return math.erf(math.sqrt(x / 2))


def chi3(x):
    return chi1(x) - math.sqrt(2 * x / math.pi) * math.exp(-x / 2)


def pearson(a, b):
    s = a + b
    if s in (0, 2 * M):
        return 0.0
    return 2 * M * (a - b) ** 2 / (s * (2 * M - s))


CHANCE = [math.comb(M, a) * P**a * (1 - P) ** (M - a) for a in range(M + 1)]
MASS = {}
for a in range(M + 1):
    for b in range(M + 1):
        x = round(pearson(a, b), 9)
        MASS[x] = MASS.get(x, 0) + CHANCE[a] * CHANCE[b]
assert abs(sum(MASS.values()) - 1) < 1e-12 and abs(pearson(12, 5) - 5.013) < 5e-4
assert abs(chi1(3.8415) - 0.95) < 1e-4 and abs(chi3(7.8147) - 0.95) < 1e-4
SIZE1 = sum(p for x, p in MASS.items() if x > 3.8415)
SIZE3 = sum(p for x, p in MASS.items() if x > 7.8147)
assert abs(SIZE1 - 0.048) < 5e-4 and abs(SIZE3 - 0.0056) < 5e-5

END = 9
XS = [0.0025 * i * i for i in range(61)]
ALT = ("A distribution function with steps rises from 0.13 at 0 to nearly 1 at 8. A solid curve goes through its steps. A dashed curve "
       "lies far below: at 2 it has the value 0.43, and the steps are near 0.85.")


def steps():
    h = MASS[0.0]
    pts = [(0, 0), (0, h)]
    for x in sorted(MASS):
        if 0 < x < END:
            pts += [(x, h), (x, h + MASS[x])]
            h += MASS[x]
    return [*pts, (END, h)]


@figure("p7-dlth-pearson-df", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def degrees(c):
    c.axes(0, END, 0, 1.05, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1], over=0.1, zero="0")
    c.construction((0, 1), (END, 1))
    c.curve(steps(), width=1.1)
    c.curve([(x, chi1(x)) for x in XS], color="ink", width=0.6)
    c.curve([(x, chi3(x)) for x in XS], color="ink", width=0.9, dash="dashed")
