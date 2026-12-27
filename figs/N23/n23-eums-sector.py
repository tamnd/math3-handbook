"""N23, Chapter 2, fig:eums-sector. The factor sec^(2m)(theta/2) in the error bound of Stirling's formula.

The curves are for m = 1, 2, 4 and 0 <= theta <= 0.9 pi, with a logarithmic scale. The program checks the values
2^m at theta = pi/2 and the largest value, sec^8(0.45 pi) = 2.8e6.
"""

import math

from mhb.figlib import FULL, figure


def factor(m, u):
    """The factor at theta = u pi."""
    return math.cos(u * math.pi / 2) ** (-2 * m)


for _m, _v in ((1, 2), (2, 4), (4, 16)):
    assert abs(factor(_m, 0.5) - _v) < 1e-12
assert abs(factor(4, 0.9) / 2.79e6 - 1) < 0.01

ALT = ("Three curves over the angle from 0 to 0.9 pi, on a logarithmic scale. All start at 1. At pi/2 they have the "
       "values 2, 4 and 16. Near the right end they climb steeply, to about 41, 1700 and 2.8 million.")


@figure("n23-eums-sector", size=(FULL * 0.76, 2.4), aspect="auto", alt=ALT)
def sector(c):
    c.axes(0, 1.0, 0, 7, xlabel=r"\theta", ylabel="", xticks=[0.25, 0.5, 0.75, 0.9],
           xticklabels=[r"\tfrac{\pi}{4}", r"\tfrac{\pi}{2}", r"\tfrac{3\pi}{4}", r"0.9\pi"], yticks=[0, 2, 4, 6],
           yticklabels=["1", "10^2", "10^4", "10^6"], over=0.03, zero="")
    c.helper((0.5, 0), (0.5, math.log10(16)))
    for m, col, dash in ((1, "series1", "solid"), (2, "series2", "dashed"), (4, "series3", "dotted")):
        c.function(lambda u, m=m: math.log10(factor(m, u)), 0, 0.9, color=col, width=1.1, dash=dash)
        c.point((0.5, math.log10(2 ** m)), color=col, r=1.4)
        c.label((0.9, math.log10(factor(m, 0.9))), f"m = {m}", pos="right", size="scriptsize", color=col, gap=3)
