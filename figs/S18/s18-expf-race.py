"""S18, Chapter 4, fig:expf-race (05-expf-vs-powers.md).

(a) y = 2^x and y = x^2 for -2 <= x <= 6 (cut at 40), crossings at -0.767, 2, 4. (b) y = 2^x, x^2 and x^3 for
0 <= x <= 12 (cut at 4200); 2^x and x^3 cross at about 1.373 and 9.940.
"""
import math

from mhb.figlib import FULL, figure

X0, C1, C2 = -0.7666647, 1.3734671, 9.9395351
assert abs(2 ** X0 - X0 ** 2) < 1e-6
assert abs(2 ** C1 - C1 ** 3) < 1e-5 and abs(2 ** C2 - C2 ** 3) < 1e-3
assert 2 ** 12 == 4096 and 12 ** 3 == 1728


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-race", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Two graphs. Left: y = 2 to the x and y = x squared for x from -2 to 6, crossing near -0.77, at 2 and at 4; after 4 the curve 2 to the x pulls away. Right: from x = 0 to 12 the curves 2 to the x, x squared and x cubed. The parabola stays low. The cube is above 2 to the x until about x = 9.94, where 2 to the x passes it and climbs to 4096 at x = 12.")
def race(a, b):
    halo_axes(a, -2.2, 6.3, 0, 41, xticks=[-2, 2, 4, 6], yticks=[4, 16, 36])
    a.function(lambda x: x * x, -2.2, 6.0, n=301, color="ink")
    a.function(lambda x: 2 ** x, -2.2, math.log2(40), n=301, color="accent")
    for p in ((X0, X0 ** 2), (2, 4), (4, 16)):
        a.point(p, color="ink")
    a.label((6.0, 36), "x^2", pos="right", color="ink")
    a.label((math.log2(40), 40), "2^x", pos="left", color="accent")
    a.caption = "the square"
    halo_axes(b, -0.3, 12.6, 0, 4300, ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[1000, 2000, 3000, 4000])
    b.function(lambda x: x * x, 0, 12, n=301, color="muted")
    b.function(lambda x: x ** 3, 0, 4200 ** (1 / 3), n=301, color="ink")
    b.function(lambda x: 2 ** x, 0, 12.0, n=301, color="accent")
    b.point((C2, C2 ** 3), color="ink", label=r"x \approx 9.94", pos="left")
    b.label((12, 144), "x^2", pos="above", color="muted")
    b.label((4200 ** (1 / 3), 4200), "x^3", pos="left", color="ink")
    b.label((12, 4096), "2^x", pos="right", color="accent")
    b.caption = "the square and the cube"
