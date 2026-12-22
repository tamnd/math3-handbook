"""D4, Chapter 12, fig:kkc-mu-p. The probability mu_p(F) against p for three up-sets, with the critical probability
of each marked.

F_1 is the family of the subsets of {1, 2, 3, 4} that contain {1, 2}, F_2 the family of the sets that meet {1, 2, 3},
and F_3 the family of the sets of edges of K_4 that hold a perfect matching. The method: the program finds mu_p(F)
for each family by a sum over all subsets of the ground set, with exact fractions, and checks at p = 1/3 that it
equals the closed forms p^2, 1 - (1 - p)^3 and 1 - (1 - p^2)^3. It computes p_c from the closed forms, checks that
mu_p(F) = 1/2 there, and checks the four digits of each value in the caption.
"""

import itertools
import math
from fractions import Fraction

from mhb.figlib import WIDE, figure

EDGES = list(itertools.combinations(range(4), 2))
MATCHINGS = [{(0, 1), (2, 3)}, {(0, 2), (1, 3)}, {(0, 3), (1, 2)}]

FAMILIES = {
    "F1": (4, lambda s: {1, 2} <= s, lambda p: p * p),
    "F2": (4, lambda s: bool(s & {1, 2, 3}), lambda p: 1 - (1 - p) ** 3),
    "F3": (6, lambda s: any(m <= {EDGES[i] for i in s} for m in MATCHINGS), lambda p: 1 - (1 - p * p) ** 3),
}


def mu(n, member, p):
    total = Fraction(0)
    for k in range(n + 1):
        for s in itertools.combinations(range(1, n + 1) if n == 4 else range(n), k):
            if member(set(s)):
                total += p ** k * (1 - p) ** (n - k)
    return total


THIRD = Fraction(1, 3)
for n, member, closed in FAMILIES.values():
    assert mu(n, member, THIRD) == closed(THIRD)

PC = {"F1": math.sqrt(0.5), "F2": 1 - 2 ** (-1 / 3), "F3": math.sqrt(1 - 2 ** (-1 / 3))}
for name, (n, member, closed) in FAMILIES.items():
    assert abs(closed(PC[name]) - 0.5) < 1e-12
assert [f"{PC[k]:.4f}" for k in ("F1", "F2", "F3")] == ["0.7071", "0.2063", "0.4542"]

ALT = ("Three increasing curves from 0 at p = 0 to 1 at p = 1, with a dashed line at height 1/2. The curve of F_2, "
       "1 - (1 - p)^3, rises first and crosses 1/2 at 0.2063. The curve of F_3, 1 - (1 - p^2)^3, crosses at 0.4542, "
       "and the curve of F_1, p^2, crosses last at 0.7071. A dot marks each crossing.")


@figure("d4-kkc-mu-p", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def mu_p(c):
    c.axes(0, 1, 0, 1, xlabel="p", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    c.segment((0, 0.5), (1, 0.5), color="muted", dash="dashed")
    ps = [i / 200 for i in range(201)]
    for color, name in (("series1", "F2"), ("series2", "F3"), ("series3", "F1")):
        closed = FAMILIES[name][2]
        c.curve([(p, closed(p)) for p in ps], color=color)
        c.point((PC[name], 0.5), r=1.8)
    c.label((0.17, 0.72), r"\mathcal{F}_2", pos="left", size="footnotesize")
    c.label((0.5, 0.72), r"\mathcal{F}_3", pos="left", size="footnotesize")
    c.label((0.8, 0.5), r"\mathcal{F}_1", pos="below right", size="footnotesize")
