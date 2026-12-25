"""N6, Chapter 13, fig:haus-similarity. The similarity dimension as the root of phi(s) = 1.

For ratios r_1, ..., r_m in (0, 1) let phi(s) = r_1^s + ... + r_m^s. Then phi(0) = m, phi decreases strictly and
tends to 0, so phi(s) = 1 has one root (def:haus-similarity-dimension). The curves are phi for the Cantor set (two
ratios 1/3), for two maps of ratios 1/2 and 1/4, and for the Sierpinski triangle (three ratios 1/2), over s in [0,
2.2]. A key at the top right gives the ratios of each curve. The dots mark the roots, found by bisection as in
alg:haus-similarity: log 2/log 3 = 0.6309, log((1 + sqrt 5)/2)/log 2 = 0.6942 and log 3/log 2 = 1.5850.

The program checks each root found by bisection against its closed form to 1e-12.
"""

import math

from mhb.figlib import FULL, figure

CASES = [([1 / 3, 1 / 3], math.log(2) / math.log(3), r"\tfrac13, \tfrac13"),
         ([1 / 2, 1 / 4], math.log((1 + math.sqrt(5)) / 2) / math.log(2), r"\tfrac12, \tfrac14"),
         ([1 / 2] * 3, math.log(3) / math.log(2), r"\tfrac12, \tfrac12, \tfrac12")]


def phi(r, s):
    return sum(x ** s for x in r)


def root(r, tol=1e-14):
    lo, hi = 0.0, 1.0
    while phi(r, hi) > 1:
        hi *= 2
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if phi(r, mid) > 1 else (lo, mid)
    return (lo + hi) / 2


ROOTS = [root(r) for r, _, _ in CASES]
assert all(abs(x - want) < 1e-12 for x, (_, want, _) in zip(ROOTS, CASES))

ALT = ("Three decreasing curves of phi of s against s from 0 to 2.2, starting at heights 2, 2 and 3. A dashed "
       "horizontal line is at height 1, and a key of the three lists of ratios is at the top right. Each curve "
       "crosses this line at a marked dot: at about 0.63, 0.69 and 1.58.")


@figure("n6-haus-similarity", size=(FULL, 2.0), aspect="auto", alt=ALT)
def similarity(c):
    c.axes(0, 2.2, 0, 3.3, xlabel="s", ylabel=r"\varphi(s)", xticks=[1, 2], yticks=[1, 2, 3], over=0.1)
    c.segment((0, 1), (2.2, 1), color="muted", width=0.5, dash="dashed")
    for i, ((r, _, text), x) in enumerate(zip(CASES, ROOTS)):
        col = f"series{i + 1}"
        c.path([(j / 200 * 2.2, phi(r, j / 200 * 2.2)) for j in range(201)], color=col, width=0.9)
        c.point((x, 1), color=col)
        c.segment((x, 0), (x, 1), color=col, width=0.4, dash="dotted")
        y = 3.15 - 0.48 * i
        c.segment((1.45, y), (1.65, y), color=col, width=0.9)
        c.label((1.65, y), r"\text{ratios }" + text, pos="right", size="footnotesize")
    c.view(-0.1, 2.4, -0.25, 3.6)
