"""G24, Chapter 3, fig:rax-signed-ratio: the signed ratio r(P) = AP/PB on the line AB.

(a) The line AB with the sign of r on each piece. (b) The graph of r(x) = x / (1 - x) for A at 0 and B at 1, with the
two dashed lines x = 1 and y = -1 that the graph does not meet. The program asserts the signs of r on sample points
of the three pieces and that r takes the value k at x = k / (1 + k).
"""

import numpy as np

from mhb.figlib import figure


def r(x):
    return x / (1.0 - x)


for x in (-3.0, -0.4):
    assert -1 < r(x) < 0
for x in (0.2, 0.7):
    assert r(x) > 0
for x in (1.3, 4.0):
    assert r(x) < -1
for k in (-5.0, -0.5, 0.0, 2.0):
    assert np.isclose(r(k / (1 + k)), k)

ALT = ("Two panels. (a) A horizontal line with the points A and B. Left of A it says -1 < r < 0, between A and B it "
       "says r > 0, and right of B it says r < -1. (b) Axes with the graph of r = x/(1-x). The graph has two "
       "branches: one rises from height -1 on the far left through the origin and up towards the dashed vertical "
       "line x = 1; the other comes from far below on the right of x = 1 and rises towards the dashed horizontal "
       "line at height -1 without reaching it.")


@figure("g24-rax-signed-ratio", size=(5.3, 2.4), panels=2, ratios=(1.0, 1.0), share=False, aspect="auto", alt=ALT)
def signed_ratio(a, b):
    a.segment((-2.6, 0), (3.6, 0), color="ink", width=0.9)
    a.point((0, 0), "A", pos="below")
    a.point((1, 0), "B", pos="below")
    a.text((-1.3, 0.35), r"$-1 < r < 0$")
    a.text((0.5, 0.35), r"$r > 0$")
    a.text((2.3, 0.35), r"$r < -1$")
    a.view(-2.8, 3.8, -2.0, 2.0)
    a.caption = "the sign of $r(P)$"
    b.axes(-4, 4, -6, 6, xlabel="x", ylabel="r", xticks=[1, 2, 3], yticks=[-4, -1, 2, 4], halo=True, bare=("0", "y-1"))
    b.segment((1, -6), (1, 6), color="muted", width=0.6, dash="dashed")
    b.segment((-4, -1), (4, -1), color="muted", width=0.6, dash="dashed")
    b.text((4.55, -1), r"$-1$")
    b.function(r, -4, 0.83, ymax=6, color="accent")
    b.function(r, 1.2, 4, ymax=6, color="accent")
    b.caption = "the graph of $r$"
