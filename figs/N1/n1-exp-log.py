"""N1, Chapter 16, fig:elem-exp-log. The exponential function and the logarithm, mirror images in the line y = x.

exp is computed from its series (40 terms) and checked against math.exp; ln is its inverse, found by bisection on exp
and checked against math.log. The marked points are (0, 1) and (1, e) on the graph of exp, and their mirror images
(1, 0) and (e, 1) on the graph of ln. The method: the program checks that each marked point lies on its graph and
that the two graphs are mirror images at sample points.
"""

import math

from mhb.figlib import WIDE, figure, style


def exp_series(x, terms=40):
    s, t = 1.0, 1.0
    for n in range(1, terms):
        t *= x / n
        s += t
    return s


def ln_bisect(y):
    a, b = -40.0, 40.0
    for _ in range(200):
        m = (a + b) / 2
        if exp_series(m) < y:
            a = m
        else:
            b = m
    return (a + b) / 2


E = exp_series(1.0)
assert abs(E - math.e) < 1e-14
for x in (-3, -1, 0, 0.5, 1.2):
    assert abs(exp_series(x) - math.exp(x)) < 1e-12 * max(1, math.exp(x))
    assert abs(ln_bisect(exp_series(x)) - x) < 1e-9
assert abs(ln_bisect(1.0)) < 1e-12 and abs(ln_bisect(E) - 1) < 1e-12

ALT = ("Two curves in the plane. The exponential curve rises from near the negative x-axis through (0, 1) and "
       "(1, e). The logarithm curve rises from near the negative y-axis through (1, 0) and (e, 1). A dashed "
       "diagonal line y = x lies between them, and dotted segments join each marked point to its mirror image.")


@figure("n1-exp-log", size=(WIDE, 3.3), aspect="equal", alt=ALT)
def exp_log(c):
    lo, hi = -3.2, 3.6
    c.axes(lo, hi, lo, hi, xlabel="x", ylabel="y", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, -1, 1, 2, 3],
           yticklabels=["-3", "-2", "-1", "", "2", "3"])
    c.label((0, 1), "1", pos="right", size="footnotesize", gap=2.6)
    c.segment((lo, lo), (hi, hi), color="muted", width=style.CONSTR, dash="dashed")
    c.function(exp_series, lo, math.log(hi), color="accent")
    c.function(ln_bisect, math.exp(lo), hi, n=400, color="ink")
    for p, q in (((0, 1), (1, 0)), ((1, E), (E, 1))):
        c.segment(p, q, color="muted", width=style.CONSTR, dash="dotted")
    c.point((0, 1), color="accent", r=1.6)
    c.point((1, E), color="accent", r=1.6)
    c.point((1, 0), r=1.6)
    c.point((E, 1), r=1.6)
    c.label((1, E), "(1, e)", pos="left", size="footnotesize")
    c.label((E, 1), "(e, 1)", pos="below right", size="footnotesize")
    c.label((0, 1), "(0, 1)", pos="above left", size="footnotesize")
    c.label((1.18, 3.25), r"y = \exp x", pos="right", color="accent", size="footnotesize")
    c.label((3.55, math.log(3.55)), r"y = \ln x", pos="above", size="footnotesize")
    c.label((hi, hi), "y = x", pos="right", color="muted", size="footnotesize")
