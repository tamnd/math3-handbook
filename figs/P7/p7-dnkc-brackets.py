"""P7, Chapter 7, fig:dnkc-brackets. (a) The density of N(0, 1), its three quartiles and the bracket of one half-line. (b) The
least and the largest value of cos(x - theta) for theta from 0.2 to 0.8. The program checks the mass 1/4 and the bracket.
"""

import math
from statistics import NormalDist

from mhb.figlib import FULL, figure

LAW = NormalDist()
QUARTILES = [LAW.inv_cdf(i / 4) for i in (1, 2, 3)]
T = 0.33
assert QUARTILES[1] < T < QUARTILES[2]
assert abs(LAW.cdf(QUARTILES[2]) - LAW.cdf(QUARTILES[1]) - 0.25) < 1e-9

XS = [-4 + 0.08 * i for i in range(101)]
THETAS = [0.2 + 0.01 * i for i in range(61)]
LOW = [min(math.cos(x - t) for t in THETAS) for x in XS]
HIGH = [max(math.cos(x - t) for t in THETAS) for x in XS]
for shown in (0.2, 0.5, 0.8):
    assert all(a - 1e-9 <= math.cos(x - shown) <= b + 1e-9 for x, a, b in zip(XS, LOW, HIGH))

ALT = ("(a) A thin bell curve over a horizontal axis with three marks. The interval between the second and the third mark is "
       "thick, and a dashed vertical line stands in it at the point t. (b) Three shifted cosine curves inside a shaded band "
       "that follows them.")


@figure("p7-dnkc-brackets", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def brackets(a, b):
    a.arrow((-3, 0), (3.2, 0), width=0.5)
    a.label((3.2, 0), "x", pos="right", gap=2)
    a.curve([(x, LAW.pdf(x)) for x in [-3 + 0.05 * i for i in range(121)]], color="ink", width=0.6)
    for i, q in enumerate(QUARTILES):
        a.tick((q, 0), (0, 1), length=5)
        a.label((q, 0), f"q_{i + 1}", pos="below", size="footnotesize", gap=4)
    a.segment((QUARTILES[1], 0), (QUARTILES[2], 0), color="accent", width=2.4)
    a.segment((T, 0), (T, 0.47), color="ink", width=0.6, dash="dashed")
    a.label((T, 0.47), "t", pos="above", size="footnotesize")
    a.caption = "half-lines"
    b.region(list(zip(XS, LOW)) + list(zip(reversed(XS), reversed(HIGH))))
    b.axes(-4, 4, -1.1, 1.1, xlabel="x", ylabel="", xticks=[-3, 3], yticks=[-1, 1], over=0.15, zero="", origin=(-4, -1.1))
    for theta in (0.2, 0.5, 0.8):
        b.curve([(x, math.cos(x - theta)) for x in XS], color="accent" if theta == 0.5 else "ink", width=0.6)
    b.caption = "shifts of the cosine"
