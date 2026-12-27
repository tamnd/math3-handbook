"""N23, Chapter 8, fig:opol-simpson. Simpson's rule and the Gauss rule with three nodes on [-1, 1].

The program checks the errors of the two rules for x^m with exact fractions, and that both rules use three nodes.
"""

import math
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

G = math.sqrt(0.6)


def simpson(m):
    return Q(1, 3) * (2 if m else 6) if m % 2 == 0 else Q(0)


def gauss(m):
    if m % 2:
        return Q(0)
    return Q(5, 9) * 2 * Q(3, 5) ** (m // 2) + (Q(8, 9) if m == 0 else 0)


def errors(rule):
    return [abs(rule(m) - Q(2, m + 1)) for m in range(0, 10, 2)]


ES, EG = errors(simpson), errors(gauss)
assert ES == [0, 0, Q(4, 15), Q(8, 21), Q(4, 9)]
assert EG[:3] == [0, 0, 0] and abs(EG[3] - 0.045714) < 1e-5 and abs(EG[4] - 0.078222) < 1e-5

ALT = ("Left: the rising curve of the exponential function from -1 to 1. Squares mark it at -1, 0 and 1. Dots mark it at 0 and "
       "near -0.77 and 0.77. Right: pairs of bars for the degrees 0, 2, 4, 6 and 8. For 0 and 2 both errors are zero. For 4 "
       "only Simpson's rule has an error, about 0.27. For 6 and 8 its bars are about 0.38 and 0.44, and the bars of the "
       "Gauss rule are about 0.05 and 0.08.")


@figure("n23-opol-simpson", size=(FULL, 2.2), aspect="auto", alt=ALT, panels=2)
def simpson_gauss(left, right):
    left.axes(-1.1, 1.1, 0, 2.9, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2], over=0.1, zero="0")
    left.function(math.exp, -1.05, 1.05, n=120, color="muted", width=1.2)
    for x in (-1, 0, 1):
        dx, dy = 0.045, 0.085
        y = math.exp(x)
        left.segment((x, 0), (x, y), color="series1", width=0.6, dash="dashed")
        left.path([(x - dx, y - dy), (x + dx, y - dy), (x + dx, y + dy), (x - dx, y + dy)], color="series1", width=0.9,
                  closed=True, fill="white")
    for x in (-G, 0, G):
        if x:
            left.segment((x, 0), (x, math.exp(x)), color="series2", width=0.6, dash="dashed")
        left.point((x, math.exp(x)), color="series2", r=1.9)
    left.label((0.5, math.exp(0.5)), "e^x", pos="above left", size="footnotesize")
    left.label((0, -0.62), r"\text{(a)}", pos="center", size="footnotesize")
    right.axes(0, 5, 0, 0.5, xlabel="m", ylabel="", xticks=[k + 0.5 for k in range(5)], xticklabels=["0", "2", "4", "6", "8"],
               yticks=[0.2, 0.4], over=0.03, zero="")
    for k in range(5):
        for e, x, col in ((ES[k], k + 0.18, "series1"), (EG[k], k + 0.52, "series2")):
            if e:
                right.polygon([(x, 0), (x + 0.3, 0), (x + 0.3, float(e)), (x, float(e))], fill=col, color=col, width=0.4)
            else:
                right.segment((x, 0), (x + 0.3, 0), color=col, width=1.6)
    right.label((3.1, 0.43), r"\text{Simpson}", pos="left", size="scriptsize", color="series1", gap=2)
    right.label((2.67, 0.05), r"\text{Gauss}", pos="above", size="scriptsize", color="series2", gap=2)
    right.label((2.5, -0.107), r"\text{(b)}", pos="center", size="footnotesize")
