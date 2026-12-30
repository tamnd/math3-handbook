"""F11, Chapter 1, fig:mltt-swap. The two ways to match the type 2 with itself.

Each panel has two copies of the elements 0 and 1 of 2, one on the left and one on the right, and an arrow from each
element on the left to its image on the right. The program takes the matchings from the permutations of {0, 1}, checks
that there are two, that each one sends different elements to different elements, and that the first is the identity
and the second the exchange. It also checks that the arrows of the exchange cross and those of the identity do not.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

H = 1.5
W = FULL / 2                         # the width of a panel
MATCHINGS = list(permutations(range(2)))
assert len(MATCHINGS) == 2
assert all(len(set(m)) == 2 for m in MATCHINGS)
assert MATCHINGS[0] == (0, 1) and MATCHINGS[1] == (1, 0)
NAMES = (r"0_{\mathbf{2}}", r"1_{\mathbf{2}}")
TITLES = ("keep each element", "exchange")
Y = (1.05, 0.45)                     # the heights of 0 and 1


def crosses(m):
    """True when the arrows i -> m[i] cross, that is when the order of the images is turned round."""
    return (Y[0] - Y[1]) * (Y[m[0]] - Y[m[1]]) < 0


assert not crosses(MATCHINGS[0]) and crosses(MATCHINGS[1])
ALT = ("Two panels. In each, the two elements 0 and 1 of the type 2 stand in a column on the left and again in a "
       "column on the right. In the left panel, titled keep each element, horizontal arrows join 0 to 0 and 1 to 1. "
       "In the right panel, titled exchange, two crossing arrows join 0 to 1 and 1 to 0.")


@figure("f11-mltt-swap", size=(FULL, H), alt=ALT)
def swap_figure(c):
    c.view(0, FULL, 0, H)
    for k, m in enumerate(MATCHINGS):
        xl, xr = k * W + 0.9, k * W + W - 0.9
        for i in range(2):
            c.point((xl, Y[i]), NAMES[i], pos="left", color="series1")
            c.point((xr, Y[i]), NAMES[i], pos="right", color="series1")
        for i in range(2):
            c.arrow((xl + 0.12, Y[i]), (xr - 0.12, Y[m[i]]), color="series2" if k else "ink", width=0.8)
        c.text((k * W + W / 2, 1.38), TITLES[k], size="footnotesize")
        c.label((xl, 0.12), r"\mathbf{2}", pos="center", size="footnotesize")
        c.label((xr, 0.12), r"\mathbf{2}", pos="center", size="footnotesize")
