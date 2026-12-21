"""N7, Chapter 10, fig:cst-weyl. The counting function N(t) of the eigenvalues of the string against sqrt(t)/pi.

The eigenvalues of -u'' = lambda u with u(0) = u(1) = 0 are n^2 pi^2, so N(t) = floor(sqrt(t)/pi). The program
counts the eigenvalues up to t directly on a grid of t, compares with the floor formula, and checks that
sqrt(t)/pi - 1 < N(t) <= sqrt(t)/pi.
"""

import math

from mhb.figlib import figure

TMAX = 400
LAMS = [n * n * math.pi ** 2 for n in range(1, 10)]


def count(t):
    return sum(1 for lam in LAMS if lam <= t)


for i in range(4001):
    t = TMAX * i / 4000
    assert count(t) == math.floor(math.sqrt(t) / math.pi)
    assert math.sqrt(t) / math.pi - 1 < count(t) <= math.sqrt(t) / math.pi + 1e-12
STEPS = [lam for lam in LAMS if lam <= TMAX]
assert len(STEPS) == 6

ALT = ("For t from 0 to 400, a staircase that is 0 up to t = pi^2, about 9.9, and then steps up by 1 at 4 pi^2, "
       "9 pi^2, 16 pi^2, 25 pi^2 and 36 pi^2, about 355, ending at the height 6. A dashed curve sqrt(t)/pi rises "
       "from 0 to about 6.4 at t = 400 and touches the top of each step at its left end.")


@figure("n7-cst-weyl", size=(3.4, 2.0), aspect="auto", alt=ALT)
def weyl(c):
    c.axes(0, 440, 0, 7, xlabel="t", ylabel="", xticks=[100, 200, 300, 400], yticks=[2, 4, 6], over=0.35)
    c.function(lambda t: math.sqrt(t) / math.pi, 0, 400, n=300, color="ink", width=0.8, dash="dashed")
    pts, level, x = [(0, 0)], 0, 0
    for lam in STEPS:
        pts += [(lam, level), (lam, level + 1)]
        level += 1
    pts.append((400, level))
    c.curve(pts, color="accent", width=1.1)
    c.label((300, math.sqrt(300) / math.pi), r"\sqrt t / \pi", pos="above left", size="scriptsize", gap=3)
    c.label((400, level), "N(t)", pos="below left", size="scriptsize", color="accent", gap=3)
