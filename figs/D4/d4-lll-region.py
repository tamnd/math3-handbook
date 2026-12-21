"""D4, Chapter 5, fig:lll-region. Where the symmetric local lemma applies, on logarithmic scales.

The axes are log10 d for 1 <= d <= 1000 and log10 p. The shaded region is p <= 1/(e(d + 1)), the condition of
cor:lll-symmetric. The solid curve is d^d/(d + 1)^(d + 1), the best bound that thm:lll-general gives with equal
weights x = 1/(d + 1). The dashed curve, for d >= 2, is Shearer's bound (d - 1)^(d - 1)/d^d (rem:lll-shearer). The
dotted line is p = 1/1000: with m = 1000 events the union bound needs p < 1/1000 for every d. The method: the program
computes the curves with logarithms, and checks for each integer d from 1 to 1000 that
1/(e(d + 1)) <= d^d/(d + 1)^(d + 1), that for d >= 2 this is less than Shearer's bound, and that at d = 1000 Shearer's
bound is less than 1.002/(e(d + 1)), and that the line p = 1/(e(d + 1)) meets p = 1/1000 at
d = 1000/e - 1, between 366 and 367.
"""

import math

from mhb.figlib import FULL, figure, style

L10 = math.log(10)


def sym(d):
    return -1 - math.log(d + 1)


def uniform(d):
    return d * math.log(d) - (d + 1) * math.log(d + 1)


def shearer(d):
    return (d - 1) * math.log(d - 1) - d * math.log(d)


for d in range(1, 1001):
    assert sym(d) <= uniform(d) + 1e-12
    if d >= 2:
        assert uniform(d) < shearer(d)
assert math.exp(shearer(1000) - sym(1000)) < 1.002
assert 366 < 1000 / math.e - 1 < 367


def curve(f, d0):
    return [(t, f(10 ** t) / L10) for t in [math.log10(d0) + (3 - math.log10(d0)) * i / 200 for i in range(201)]]


Y0 = -4.5
ALT = ("A plot with log d from d = 1 to 1000 across and log p up. A shaded region lies under a falling line from "
       "p = 0.18 at d = 1 to p = 0.00037 at d = 1000. A solid curve lies a little above the line at the left and "
       "meets it at the right. A dashed curve starts at p = 0.25 at d = 2 and also meets the line at the right. A "
       "dotted level line at p = 0.001 cuts all of them near d = 367.")


@figure("d4-lll-region", size=(FULL, 2.4), aspect="auto", alt=ALT)
def region(c):
    c.axes(0, 3.1, Y0, 0, xlabel="d", ylabel="p", xticks=[0, 1, 2, 3], yticks=[-4, -3, -2, -1, 0],
           xticklabels=["1", "10", "100", "1000"],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(0, Y0), zero="")
    top = curve(sym, 1)
    c.region(top + [(3, Y0), (0, Y0)])
    c.curve(top, color="accent", width=style.VECTOR)
    c.curve(curve(uniform, 1), color="ink", width=style.VECTOR)
    c.curve(curve(shearer, 2), color="muted", width=style.VECTOR, dash="dashed")
    c.segment((0, -3), (3.05, -3), color="muted", width=style.CTRL, dash="dotted")
    c.label((0.9, -3.4), r"e p (d + 1) \le 1", pos="center", size="footnotesize")
    c.label((3.05, -3), r"p = 1/1000", pos="right", size="footnotesize")
