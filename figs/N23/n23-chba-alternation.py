"""N23, Chapter 12, fig:chba-alternation. The error of the best polynomial of degree 5 for exp(x) on [-1, 1].

The program checks that the error takes the values +-4.52055e-5 with alternate signs at the seven points of the caption and that no value on
a fine grid is larger.
"""

import math

from mhb.figlib import figure

C = (1.0000447502942726, 1.0000383465085096, 0.49919698263496893, 0.16642465613375634, 0.04379369637407617, 0.008738191001535542)
D = 4.520551192611e-5
XS = [-1, -0.860197000052, -0.482392330826, 0.0236935531677, 0.517926085566, 0.872037197497, 1]


def error(x):
    s = 0.0
    for a in reversed(C):
        s = s * x + a
    return math.exp(x) - s


for _i, _x in enumerate(XS):
    assert abs(error(_x) - (-1) ** _i * D) < 1e-13
assert max(abs(error(-1 + k / 2000)) for k in range(4001)) < D + 1e-13

ALT = ("A solid curve over x from minus 1 to 1 that swings between two level lines. It meets them at seven dots: at the left end on the "
       "upper line, then by turns on the lower and the upper line, and at the right end on the upper line. The dots lie closer "
       "together near the ends.")


@figure("n23-chba-alternation", size=(4.77, 2.3), aspect="auto", alt=ALT)
def alternation(c):
    c.axes(-1.08, 1.02, -5.4, 5.48, xlabel="x", ylabel="10^{-5}", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-4, -2, 0, 2, 4],
           over=0.12, zero="", origin=(-1.08, -5.4))
    c.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    for s in (-1, 1):
        c.segment((-1, s * D * 1e5), (1, s * D * 1e5), color="muted", width=0.4)
    c.function(lambda x: 1e5 * error(x), -1, 1, n=500, color="series1", width=1.3)
    for x in XS:
        c.point((x, 1e5 * error(x)), color="series1", r=1.9)
