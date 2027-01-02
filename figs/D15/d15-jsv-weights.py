"""D15, Chapter 12, fig:jsv-weights. The shares of the 17 classes for the graph H_1 of Section 11.8, with the hole
weights 1 and with the ideal hole weights.

H_1 is bipartite with the rows u, x_1, b_1, x_2 and the columns a_1, y_1, y_2, v. The activities are 1 on its 8
edges and 1/24 = 1/4! on the 8 other pairs of K_{4,4}, the end value of the schedule of thm:jsv-annealing for
n = 4. The program computes lambda(M) and each lambda(M(u, v)) exactly by permutations, with fractions. With all
hole weights 1 the shares range from about 0.0035 to about 0.163, and the perfect matchings get about 0.097. With
the ideal weights w* = lambda(M)/lambda(M(u, v)) each class gets exactly 1/17. It checks that H_1 itself has one
perfect matching and 10 near-perfect matchings, and that 7 of its 16 classes are empty, as in pit:jsv-empty-classes.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

A = [[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 1], [1, 0, 1, 0]]
N = 4
ZETA = Fraction(1, 24)
LAM = [[Fraction(1) if A[i][j] else ZETA for j in range(N)] for i in range(N)]


def weight(rows, cols, lam):
    s = Fraction(0)
    for p in itertools.permutations(cols):
        t = Fraction(1)
        for i, j in zip(rows, p):
            t *= lam[i][j]
        s += t
    return s


def count(rows, cols):
    return sum(1 for p in itertools.permutations(cols) if all(A[i][j] for i, j in zip(rows, p)))


PM = weight(range(N), range(N), LAM)
KEYS = [(u, v) for u in range(N) for v in range(N)]
CLS = {}
CNT = {}
for u, v in KEYS:
    rows = [i for i in range(N) if i != u]
    cols = [j for j in range(N) if j != v]
    CLS[(u, v)] = weight(rows, cols, LAM)
    CNT[(u, v)] = count(rows, cols)
assert count(range(N), range(N)) == 1 and sum(CNT.values()) == 10
assert sum(1 for k in KEYS if CNT[k] == 0) == 7
Z1 = PM + sum(CLS.values())
FLAT = [PM / Z1] + [CLS[k] / Z1 for k in KEYS]
assert sum(FLAT) == 1
assert abs(float(PM / Z1) - 0.0972) < 1e-4
assert abs(float(min(FLAT)) - 0.00347) < 1e-5 and abs(float(max(FLAT)) - 0.16254) < 1e-5
WSTAR = {k: PM / CLS[k] for k in KEYS}
ZS = PM + sum(WSTAR[k] * CLS[k] for k in KEYS)
IDEAL = [PM / ZS] + [WSTAR[k] * CLS[k] / ZS for k in KEYS]
assert all(x == Fraction(1, 17) for x in IDEAL)

BW, SY = 0.16, 14.0
GAP = 3.6


def bars(c, ox, vals, color):
    for k, x in enumerate(vals):
        x0 = ox + BW * k + 0.02
        h = SY * float(x)
        c.region([(x0, 0), (x0 + BW - 0.04, 0), (x0 + BW - 0.04, h), (x0, h)], color=color, k=0.45, edge=color)
    c.path([(ox - 0.1, 0), (ox + BW * 17 + 0.1, 0)], color="ink", width=style.AXIS)
    c.segment((ox - 0.1, SY / 17), (ox + BW * 17 + 0.1, SY / 17), color="ink", width=style.CTRL, dash="dashed")
    c.label((ox + BW / 2, 0), r"\mathcal{M}", pos="below", size="scriptsize", gap=2.5)


ALT = ("Two bar charts side by side with the same vertical scale, 17 bars each. The first bar of each chart is the "
       "class M of the perfect matchings, and the other 16 bars are the classes M(u, v) in the order of the rows and "
       "then the columns. A dashed horizontal line marks the height 1/17 in both charts. Left chart, with the hole "
       "weights 1: the bars have very different heights; the tallest, about 0.16, is more than twice the dashed "
       "line, and several bars are tiny, the smallest about 0.0035. The bar of M is at about 0.097. Right chart, "
       "with the ideal hole weights: all 17 bars reach the dashed line exactly.")


@figure("d15-jsv-weights", size=(0.9 * FULL, 1.9), alt=ALT)
def draw(c):
    bars(c, 0.0, FLAT, "series2")
    bars(c, GAP, IDEAL, "series1")
    c.path([(-0.1, 0), (-0.1, SY * 0.175)], color="ink", width=style.AXIS, arrow="->")
    for y, t in ((0.1, "0.1"), (Fraction(1, 17), r"\tfrac{1}{17}")):
        c.tick((-0.1, SY * float(y)), (1, 0))
        c.label((-0.1, SY * float(y)), t, pos="left", size="scriptsize", gap=2.6)
    c.label((BW * 8.5, SY * 0.175), r"w = 1", pos="above", size="footnotesize", gap=2.0)
    c.label((GAP + BW * 8.5, SY * 0.175), r"w = w^*", pos="above", size="footnotesize", gap=2.0)
