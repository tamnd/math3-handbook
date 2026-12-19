"""N5, Chapter 5, fig:laur-removable.

The graph of sin x / x for -12 <= x <= 12. It is not defined at 0 and tends to 1 there; the point (0, 1) fills the
hole. The zeros are the points k pi with k nonzero.

The method: the program checks the limit at 0 and the zeros.
"""

import math

from mhb.figlib import WIDE, figure


def sinc(x):
    return math.sin(x) / x


assert abs(sinc(1e-6) - 1) < 1e-11
assert all(abs(sinc(k * math.pi)) < 1e-15 for k in (1, 2, 3, -1, -2, -3))
XS = [-12 + 24 * k / 800 for k in range(801)]
LEFT = [(x, sinc(x)) for x in XS if x < -1e-9]
RIGHT = [(x, sinc(x)) for x in XS if x > 1e-9]
ALT = ("The graph of sine x over x from -12 to 12. It peaks at height 1 at x = 0, where a dot fills a small hole, "
       "and oscillates with decreasing height on both sides, crossing 0 at multiples of pi.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-laur-removable", size=(WIDE, 1.7), aspect="auto", alt=ALT)
def removable(a):
    a.view(-13, 13.5, -0.45, 1.25)
    halo_axes(a, -12.5, 12.5, -0.35, 1.1, xlabel="x", ylabel="", xticks=[-3 * math.pi, -2 * math.pi, -math.pi, math.pi,
           2 * math.pi, 3 * math.pi], xticklabels=[r"-3\pi", r"-2\pi", r"-\pi", r"\pi", r"2\pi", r"3\pi"],
           yticks=[1], over=0.5)
    a.curve(LEFT, color="accent", width=0.9)
    a.curve(RIGHT, color="accent", width=0.9)
    a.point((0, 1), color="accent", r=2.0)
    a.label((2.2, 0.85), r"\frac{\sin x}{x}", pos="right", size="scriptsize")
