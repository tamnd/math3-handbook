"""D9, Chapter 5, fig:tlrn-cubes. The function f on 5 bits that equals chi_{1,2} except at four points, the points
whose sets of -1 coordinates are {}, {1,2,3}, {3,4} and {1,4,5} (ex:tlrn-correction). For each of the 32 sets S, in
the order of decreasing hat f(S), a light bar shows hat f(S)^2 and a dark bar hat f(S)^3.

The program computes the coefficients exactly and checks: hat f({1,2}) = 3/4, every other |hat f(S)| is at most 1/4,
the squares sum to 1 (Parseval), and the BLR rejection 1/2 - 1/2 sum hat f(S)^3 is at least dist = 1/8, as
thm:tlrn-blr says.
"""

from fractions import Fraction
from itertools import combinations, product
from math import prod

from mhb.figlib import figure, style

N = 5
PTS = list(product([1, -1], repeat=N))
ERR = [set(), {1, 2, 3}, {3, 4}, {1, 4, 5}]
ERRPTS = {tuple(-1 if i + 1 in e else 1 for i in range(N)) for e in ERR}
assert len(ERRPTS) == 4


def f(x):
    v = x[0] * x[1]
    return -v if x in ERRPTS else v


SETS = [S for k in range(N + 1) for S in combinations(range(N), k)]
HAT = {S: Fraction(sum(f(x) * prod(x[i] for i in S) for x in PTS), 2**N) for S in SETS}
assert HAT[(0, 1)] == Fraction(3, 4)
assert all(abs(v) <= Fraction(1, 4) for S, v in HAT.items() if S != (0, 1))
assert sum(v * v for v in HAT.values()) == 1
ACC = Fraction(1, 2) + Fraction(1, 2) * sum(v**3 for v in HAT.values())
dist = Fraction(sum(1 for x in PTS if f(x) != x[0] * x[1]), 2**N)
assert dist == Fraction(1, 8) and dist <= 1 - ACC
ORDER = sorted(SETS, key=lambda S: (-HAT[S], len(S), S))
assert ORDER[0] == (0, 1)

ALT = ("A bar chart with 32 pairs of bars, one pair for each set S, sorted from the largest coefficient to the "
       "smallest. In each pair the light bar is the square of the coefficient and the dark bar is its cube. The "
       "first pair, for the set {1, 2}, has a light bar at 0.5625 and a dark bar at 0.42. All other bars are lower "
       "than 0.07. Most dark bars are too short to see, and three of them go a little below 0.")


@figure("d9-tlrn-cubes", size=(4.25, 2.0), aspect="auto", alt=ALT)
def cubes(c):
    c.axes(-0.8, 31.8, -0.05, 0.62, xlabel="", ylabel="", xticks=(), yticks=[0, 0.25, 0.5],
           origin=(-0.8, 0), over=0.04)
    for j, S in enumerate(ORDER):
        v = HAT[S]
        sq = [(j - 0.4, 0), (j, 0), (j, float(v * v)), (j - 0.4, float(v * v))]
        cu = [(j, 0), (j + 0.4, 0), (j + 0.4, float(v**3)), (j, float(v**3))]
        c.region(sq, color="accent", k=0.7)
        c.polygon(sq, color="ink", width=style.CTRL)
        if v != 0:
            c.region(cu, color="accent", k=0.0)
    c.label((0, 0.5625), r"\{1, 2\}", pos="right", gap=6, size="footnotesize")
    c.text((25.0, 0.42), r"light: $\hat{f}(S)^2$", pos="center", size="footnotesize")
    c.text((25.0, 0.33), r"dark: $\hat{f}(S)^3$", pos="center", size="footnotesize")
