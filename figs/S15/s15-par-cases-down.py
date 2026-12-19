"""S15, Chapter 9, fig:par-cases-down (03-par-general.md).

Three panels for a < 0: the parabolas y = -(x - 1)^2 + k for three values of k, with two, one and no
x-intercepts. The panel caption gives the sign of the discriminant.
"""
from math import sqrt

from mhb.figlib import FULL, figure

S = -1
KS = [-2 * S, 0, S]
# D of S*(x^2 - 2x + 1) + k is 4 - 4*S*(S + k) = -4*S*k
assert [-4 * S * k for k in KS] == [8, 0, -4]
NAMES = ["D > 0", "D = 0", "D < 0"]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-cases-down", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt="Three panels with the same downward parabola at three heights. In the first it crosses the x-axis twice, in the second its vertex touches the x-axis, and in the third it does not meet the x-axis.")
def cases(a, b, d):
    for panel, k, name in zip((a, b, d), KS, NAMES):
        halo_axes(panel, -1.4, 3.4, -3.4, 3.4, xticks=[1, 2], yticks=[-2, 2], grid=True)
        lim = 3.2 - S * k
        m = sqrt(lim)
        panel.function(lambda x, k=k: S * (x - 1) ** 2 + k, 1 - m, 1 + m, color="ink")
        panel.point((1, k), color="accent")
        if k * S < 0:
            r = sqrt(-S * k)
            panel.point((1 - r, 0), color="accent")
            panel.point((1 + r, 0), color="accent")
        panel.caption = "$" + name + "$"
