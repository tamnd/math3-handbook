"""D3, Chapter 12, fig:kur-heawood. The Heawood number H(g) = floor((7 + sqrt(1 + 48 g)) / 2) for g = 0, ..., 10.

The dots are the values H(g), the curve is (7 + sqrt(1 + 48 g)) / 2 for real g in [0, 10]. The method: the program
computes H(g) with integer square roots, checks H(0) = 4, H(1) = 7 and H(10) = 14, checks that each dot lies on or
under the curve, and checks that H(g) is the largest h with (h - 3)(h - 4) <= 12 g, the inequality of the proof of
thm:kur-heawood.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402,F401


def curve(g):
    return (7 + math.sqrt(1 + 48 * g)) / 2


def heawood(g):
    return (7 + math.isqrt(1 + 48 * g)) // 2


H = [heawood(g) for g in range(11)]
assert H[0] == 4 and H[1] == 7 and H[10] == 14
assert all(h <= curve(g) + 1e-12 for g, h in enumerate(H))
assert all((h - 3) * (h - 4) <= 12 * g < (h - 2) * (h - 3) for g, h in enumerate(H))
Y = 0.2

ALT = ("A plot with the genus g from 0 to 10 across and the number of colors up the side. A rising curve starts "
       "at 4 for g = 0 and reaches about 14.5 at g = 10. Dots sit on or under it at the whole numbers below the "
       "curve: 4, 7, 8, 9, 10, 11, 12, 12, 13, 13, 14.")


@figure("d3-kur-heawood", size=(3.2, 2.2), alt=ALT)
def heawood_plot(c):
    c.axes(0, 10, 0, 15 * Y, xlabel="g", ylabel="H(g)", xticks=list(range(0, 11, 2)), yticks=[k * Y for k in
           (4, 7, 10, 14)], yticklabels=["4", "7", "10", "14"])
    c.curve([(t / 20, curve(t / 20) * Y) for t in range(201)], color="accent")
    for g, h in enumerate(H):
        c.point((g, h * Y), r=2.2)
