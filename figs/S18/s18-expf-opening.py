"""S18, Chapter 4, fig:expf-opening (index.md).

y = x^2 and y = 2^x for -2.5 <= x <= 5, with the three crossings at about -0.767, 2 and 4.
"""
from mhb.figlib import FULL, figure

X0 = -0.7666647
assert abs(2 ** X0 - X0 ** 2) < 1e-6
assert 2 ** 2 == 2 ** 2 and 2 ** 4 == 4 ** 2
assert 2 ** 5 == 32 and 5 ** 2 == 25


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw, halo=True)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-opening", size=(FULL, 2.3), aspect="auto", alt="The parabola y = x squared and the curve y = 2 to the x for x from -2.5 to 5. The curve 2 to the x stays close to the x-axis on the left and rises steeply on the right. The two cross three times: near x = -0.77, at (2, 4) and at (4, 16). After x = 4 the curve 2 to the x is above the parabola.")
def opening(c):
    halo_axes(c, -2.6, 5.2, 0, 33, xticks=[-2, -1, 1, 2, 3, 4, 5], yticks=[4, 8, 16, 25])
    c.function(lambda x: x * x, -2.6, 5.0, n=301, color="ink")
    c.function(lambda x: 2 ** x, -2.6, 5.0, n=301, color="accent")
    c.point((X0, X0 ** 2), color="ink")
    c.point((2, 4), color="ink", label="(2, 4)", pos="above left")
    c.point((4, 16), color="ink", label="(4, 16)", pos="left", halo=True)
    c.label((5.0, 25), "y = x^2", pos="right", color="ink")
    c.label((5.0, 32), "y = 2^x", pos="right", color="accent")
