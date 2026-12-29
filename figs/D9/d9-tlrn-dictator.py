"""D9, Chapter 5, fig:tlrn-dictator. The 256 functions f on 3 bits. The horizontal place is the probability delta that
the dictator test rejects f: the test runs the BLR test and the election test independently, so it accepts with the
product of 1/2 + 1/2 sum hat f(S)^3 and 3/4 - 3/4 Stab_{-1/3}[f]. The vertical place is min_i dist(f, x_i).

The program computes both with fractions and checks: the table of ex:tlrn-dictator-table; every f with
delta < 1/8 is delta-close to a dictator (thm:tlrn-dictator), and in fact the only such f are the three dictators;
and the least delta of a function that is not delta-close to a dictator is 2/9, as the text says.
"""

from fractions import Fraction
from itertools import combinations, product
from math import prod

from mhb.figlib import figure, style

N = 3
PTS = list(product([1, -1], repeat=N))
SETS = [S for k in range(N + 1) for S in combinations(range(N), k)]


def data(f):
    hat = {S: Fraction(sum(f[x] * prod(x[i] for i in S) for x in PTS), 2**N) for S in SETS}
    blr = Fraction(1, 2) + Fraction(1, 2) * sum(v**3 for v in hat.values())
    stab = sum(Fraction(-1, 3)**len(S) * v * v for S, v in hat.items())
    elec = Fraction(3, 4) - Fraction(3, 4) * stab
    dist = min((1 - hat[(i,)]) / 2 for i in range(N))
    return blr, elec, 1 - blr * elec, dist


def table(g):
    return {x: g(x) for x in PTS}


assert data(table(lambda x: x[0]))[:2] == (1, 1)
assert data(table(lambda x: prod(x)))[:2] == (1, Fraction(7, 9))
assert data(table(lambda x: 1 if sum(x) > 0 else -1))[:2] == (Fraction(5, 8), Fraction(17, 18))

ALL = [data(dict(zip(PTS, v)))[2:] for v in product([1, -1], repeat=2**N)]
assert len(ALL) == 256
assert all(d <= delta for delta, d in ALL if delta < Fraction(1, 8))
assert min(delta for delta, d in ALL if d > delta) == Fraction(2, 9)
assert sum(1 for delta, d in ALL if delta == 0) == 3
assert all(delta == 0 and d == 0 for delta, d in ALL if delta < Fraction(1, 8))

ALT = ("A square plot with the rejection probability delta from 0 to 1 across and the distance to the nearest "
       "dictator from 0 to 1 up. There are dots for the 256 functions on 3 bits, many on top of each other. A thin "
       "diagonal line goes from the corner 0, 0 to the corner 1, 1. A dashed vertical line stands at delta = 1/8. "
       "Left of the dashed line the only dots are at the corner 0, 0, which are the three dictators. The first dot "
       "above the diagonal is at delta = 2/9.")


@figure("d9-tlrn-dictator", size=(3.2, 3.0), alt=ALT)
def dictator(c):
    c.axes(0, 1, 0, 1, xlabel=r"\delta", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[0.25, 0.5, 0.75, 1], over=0.08)
    c.segment((0, 0), (1, 1), color="muted", width=style.CTRL)
    c.segment((0.125, 0), (0.125, 1.0), color="accent", width=style.CTRL, dash="dashed")
    c.label((0.125, 0.93), r"\delta = \tfrac{1}{8}", pos="right", gap=4, size="footnotesize")
    c.text((0.02, 1.08), "distance", pos="right", size="footnotesize")
    c.scatter([(float(a), float(b)) for a, b in ALL], color="ink", r=1.6)
