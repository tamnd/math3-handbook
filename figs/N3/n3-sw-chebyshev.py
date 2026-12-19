"""N3, Chapter 14, fig:sw-chebyshev.

The Chebyshev polynomial T_5(x) = 16 x^5 - 20 x^3 + 5 x on [-1, 1], with dots at the six points cos(k pi/5)
where it takes the values +1 and -1 with alternating signs.

The method: the program checks T_5(cos t) = cos 5t on a grid, the values (-1)^k at the dots, and the bound
|T_5| <= 1.
"""

import math

from mhb.figlib import FULL, figure


def t5(x):
    return 16 * x ** 5 - 20 * x ** 3 + 5 * x


assert all(abs(t5(math.cos(j / 100)) - math.cos(5 * j / 100)) < 1e-12 for j in range(315))
PTS = [math.cos(k * math.pi / 5) for k in range(6)]
assert all(abs(t5(p) - (-1) ** k) < 1e-12 for k, p in enumerate(PTS))
assert all(abs(t5(-1 + j / 1000)) <= 1 + 1e-12 for j in range(2001))
ALT = ("A wave-like polynomial curve on [-1, 1] that swings between the dashed lines at heights 1 and -1. It touches "
       "them six times, alternately at the top and at the bottom, at dots that are closer together near the two "
       "ends of the interval.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-sw-chebyshev", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def chebyshev(a):
    halo_axes(a, -1.1, 1.1, -1.25, 1.25, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[-1, 1],
                 xticklabels=["-1", "0", "1"], yticklabels=["-1", "1"])
    for v in (-1, 1):
        a.segment((-1, v), (1, v), color="muted", width=0.5, dash="dashed")
    a.function(t5, -1, 1, n=400, color="series1", width=1.1)
    for p in PTS:
        a.point((p, t5(p)), r=1.6, color="series1")
    a.label((0.15, t5(0.15)), "T_5", pos="right", size="footnotesize", color="series1")
