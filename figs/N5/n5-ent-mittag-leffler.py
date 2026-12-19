"""N5, Chapter 11, fig:ent-mittag-leffler.

Panel (a): f(x) = sum_{n >= 1} (1/(x - n) + 1/n) on -1 < x < 4.6, with poles at 1, 2, 3, 4 and f(0) = 0. Panel (b): the
partial sums at x = 0.3 for N = 1, ..., 40, without the terms 1/n (open dots) and with them (dots). The first fall
like -log N, the second settle at f(0.3) = -0.643.

The method: f is the sum up to M = 20000 (2000 for the graph) plus the tail estimate -x/M. The program checks f(0.3) against
psi(0.7) + gamma = -0.6428, and the fall of the first partial sums against -log N.
"""

import math

from mhb.figlib import FULL, figure

M = 20000
X = 0.3


def f(x, m=M):
    if min(abs(x - n) for n in range(1, 5)) < 1e-9:
        return math.nan
    return sum(1 / (x - n) + 1 / n for n in range(1, m + 1)) - x / m


def plain(n, x):
    return sum(1 / (x - k) for k in range(1, n + 1))


def fixed(n, x):
    return sum(1 / (x - k) + 1 / k for k in range(1, n + 1))


FX = f(X)
assert abs(FX + 0.6428) < 1e-4 and round(FX, 3) == -0.643
assert f(0.0) == 0.0
assert abs(plain(40, X) + math.log(40) + 0.5772 - FX) < 0.02
assert abs(fixed(40, X) - FX) < 0.01
NS = list(range(1, 41))
ALT = ("Two panels. On the left, a graph over x from -1 to 4.6 with dashed vertical lines at 1, 2, 3 and 4. The "
       "curve passes through the origin, falls to minus infinity at 1 and comes down from plus infinity after "
       "each pole. On the right, two rows of dots for N from 1 to 40: the open dots fall steadily to about -5, and the "
       "filled dots stay near a dashed horizontal line at -0.643.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-ent-mittag-leffler", size=(FULL, 1.8), panels=2, share=False, ratios=(1.25, 1), aspect="auto", alt=ALT)
def mittag_leffler(a, b):
    a.view(-1.2, 5.0, -6.3, 6.5)
    halo_axes(a, -1, 4.6, -6, 6, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[-4, 4], over=0.15)
    for n in range(1, 5):
        a.segment((n, -6), (n, 6), color="muted", width=0.5, dash="dashed")
    a.function(lambda x: f(x, 2000), -1, 4.6, n=1500, ymax=8, color="series1", width=1.0)
    a.point((0, 0), color="ink", r=1.5)
    a.caption = "The function $f$ with poles at $1, 2, 3, 4$"
    b.view(-3, 45, -5.6, 0.6)
    halo_axes(b, 0, 41, -5.5, 0.2, xlabel="N", ylabel="", xticks=[10, 20, 30], yticks=[-4, -2, 0], origin=(0, -5.5),
           over=1.5)
    b.segment((0, FX), (41, FX), color="ink", width=0.6, dash="dashed")
    for n in NS:
        b.point((n, plain(n, X)), color="series3", hollow=True, r=1.1)
        b.point((n, fixed(n, X)), color="series2", r=1.1)
    b.caption = "Partial sums at $x = 0.3$"
