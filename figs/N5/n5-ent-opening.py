"""N5, Chapter 11, fig:ent-opening.

The partial products P_N(x) = pi x prod_{n <= N} (1 - x^2/n^2) for N = 1, 3 and 10 (thin) and sin(pi x) (thick) on
[-3, 3]. At x = 1/2 the values are 1.178, 1.074 and 1.024, and the limit is 1.

The method: the program checks the three values at 1/2, the zeros of P_N, and that the error at 1/2 decreases in N.
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 3, 10)


def p(n, x):
    v = math.pi * x
    for k in range(1, n + 1):
        v *= 1 - x * x / (k * k)
    return v


VALS = [round(p(n, 0.5), 3) for n in NS]
assert VALS == [1.178, 1.074, 1.024]
for n in NS:
    for k in range(-n, n + 1):
        assert abs(p(n, k)) < 1e-9
assert abs(p(10, 0.5) - 1) < abs(p(3, 0.5) - 1) < abs(p(1, 0.5) - 1)
ALT = ("A graph over x from -3 to 3. The thick sine curve sin pi x has zeros at the integers and height 1. Three "
       "thin curves follow it near 0 with the same zeros up to 1, 3 and 10, and leave it farther out, the one for N "
       "= 1 at once after x = 1, the one for N = 10 slowly, with a wave of height about 1.8 between 2 and 3.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-ent-opening", size=(FULL * 0.62, 1.75), aspect="auto", alt=ALT)
def opening(a):
    a.view(-3.3, 3.5, -2.4, 2.5)
    halo_axes(a, -3.1, 3.1, -2.2, 2.2, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-1, 1],
           over=0.2)
    for n, col in zip(NS, ("series1", "series2", "series3")):
        a.function(lambda x, n=n: p(n, x), -3.1, 3.1, n=900, ymax=3.0, color=col, width=0.7)
    a.function(lambda x: math.sin(math.pi * x), -3.1, 3.1, n=600, color="ink", width=1.2)
    a.label((1.1, -2.0), "N = 1", pos="left", size="scriptsize", color="series1", math=False)
    a.label((-1.6, p(3, -1.6)), "N = 3", pos="above", size="scriptsize", color="series2", math=False)
    a.label((2.5, p(10, 2.5)), "N = 10", pos="above", size="scriptsize", color="series3", math=False)
