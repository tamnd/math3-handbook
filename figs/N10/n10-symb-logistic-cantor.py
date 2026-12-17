"""N10, Chapter 8, fig:symb-logistic-cantor. The first four stages of the set Lambda of the points whose orbits
under f(x) = 5x(1 - x) stay in [0, 1].

(a) The graph of f^2 on the points with f(x) in [0, 1], cut at the height 1: four branches, each of which maps an
interval of the second stage onto [0, 1]. (b) The stages Lambda_n, the points with f^k(x) in [0, 1] for k <= n, for
n = 1, ..., 4, made of 2^n intervals (alg:symb-itinerary). The program checks that each stage has 2^n disjoint
intervals, nested in the previous ones, that f^2 maps each interval of the second stage onto [0, 1], that |f'| >=
sqrt 5 on Lambda_1, and that the intervals of stage n are at most a 5^-((n-1)/2) long, with a = 0.2764 the length of
the intervals of the first stage.
"""

import math

from n10kit import iterate
from n10symb import all_words, logistic, logistic_interval

from mhb.figlib import FULL, figure, style

MU = 5.0
F = logistic(MU)
F2 = iterate(F, 2)
A = (1 - math.sqrt(1 - 4 / MU)) / 2
assert abs(A - 0.2764) < 1e-4 and abs(MU * (1 - 2 * A) - math.sqrt(5)) < 1e-12
STAGES = {n: sorted(logistic_interval(MU, w) for w in all_words(n)) for n in range(1, 5)}
for n, ivs in STAGES.items():
    assert len(ivs) == 2 ** n and all(b < c for (_, b), (c, _) in zip(ivs, ivs[1:]))
    assert all(b - a <= A * 5 ** (-(n - 1) / 2) + 1e-12 for a, b in ivs)
    if n > 1:
        assert all(any(p <= a and b <= q for p, q in STAGES[n - 1]) for a, b in ivs)
for a, b in STAGES[2]:
    assert sorted((F2(a), F2(b))) == [0.0, 1.0] or (abs(min(F2(a), F2(b))) < 1e-12
                                                   and abs(max(F2(a), F2(b)) - 1) < 1e-12)

ALT = ("Two panels. Left: in the unit square, four steep branches of a curve, each running between the bottom "
       "edge and the top edge, over four short intervals of the horizontal axis. Right: four rows of bars: two "
       "bars, then four, eight and sixteen, each row inside the one above, the bars shrinking quickly.")


@figure("n10-symb-logistic-cantor", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.3), aspect="auto", alt=ALT)
def stages(a, b):
    a.view(-0.12, 1.12, -0.12, 1.14)
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.06)
    a.path([(0, 1), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
    for lo, hi in STAGES[1]:
        pts = [(lo + (hi - lo) * k / 400,) for k in range(401)]
        pts = [(x, F2(x)) for (x,) in pts if 0 <= F2(x) <= 1 + 1e-12]
        run = []
        for p, q in zip(pts, pts[1:]):
            run.append(p)
            if q[0] - p[0] > 1.5 * (hi - lo) / 400:
                a.path(run, color="ink", width=style.CURVE)
                run = []
        a.path(run + [pts[-1]], color="ink", width=style.CURVE)
    for lo, hi in STAGES[2]:
        a.path([(lo, 0), (hi, 0)], color="accent", width=2.4)
    b.view(-0.16, 1.02, -4.5, -0.5)
    for n, ivs in STAGES.items():
        b.text((-0.03, -n), f"$n = {n}$", pos="left", size="scriptsize")
        for lo, hi in ivs:
            b.path([(lo, -n), (hi, -n)], color="accent", width=2.4)
