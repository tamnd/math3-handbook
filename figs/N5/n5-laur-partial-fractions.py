"""N5, Chapter 5, fig:laur-partial-fractions.

f(x) = 1/((x - 1)^2 (x + 1)) on [-3, 3] (solid), its principal part 1/(4(x + 1)) at -1 (dashed) and its principal
part -1/(4(x - 1)) + 1/(2(x - 1)^2) at 1 (dotted). The function is the sum of the two principal parts.

The method: the program checks the sum at sample points, and f(0) = 1.
"""

from mhb.figlib import HALF, figure


def f(x):
    return 1 / ((x - 1) ** 2 * (x + 1))


def p_minus(x):
    return 1 / (4 * (x + 1))


def p_plus(x):
    return -1 / (4 * (x - 1)) + 1 / (2 * (x - 1) ** 2)


for x in (-2.5, -0.5, 0.0, 0.3, 2.0, 3.0):
    assert abs(f(x) - p_minus(x) - p_plus(x)) < 1e-12
assert f(0.0) == 1.0
YMAX = 3.2
ALT = ("A graph from x = -3 to 3 with vertical asymptotes at -1 and 1. The solid curve goes to minus infinity at "
       "-1 from the left and plus infinity from the right, and to plus infinity on both sides of 1. A dashed "
       "hyperbola follows it near -1 and a dotted curve follows it near 1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-laur-partial-fractions", size=(HALF, 2.1), aspect="auto", alt=ALT)
def partial_fractions(a):
    a.view(-3.3, 3.5, -3.5, 3.6)
    halo_axes(a, -3, 3, -3.2, 3.2, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-2, 2], over=0.25)
    a.function(f, -3, 3, n=1200, ymax=YMAX, color="ink", width=1.0)
    a.function(p_minus, -3, 3, n=1200, ymax=YMAX, color="series1", width=0.8, dash="dashed")
    a.function(p_plus, -3, 3, n=1200, ymax=YMAX, color="series2", width=0.8, dash="dotted")
