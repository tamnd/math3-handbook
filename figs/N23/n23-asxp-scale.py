"""N23, Chapter 5, fig:asxp-scale. Three asymptotic scales for x to infinity, as graphs of ln(phi_n) against ln x.

With L = ln x from 1 to 5 the curves are -n ln L for the powers of 1/ln x, -n L for the powers of 1/x, and -n e^(L/2) for
the powers of exp(-sqrt x). The program checks that the distance between neighbors grows in each scale and that it is
ln 5 = 1.6 in the first scale at x = e^5 = 148.
"""

import math

from mhb.figlib import FULL, figure

SCALES = [(math.log, 5), (lambda L: L, 5), (lambda L: math.exp(L / 2), 3)]
LS = [1 + i / 20 for i in range(81)]
assert all(g(b) > g(a) for g, _ in SCALES for a, b in zip(LS, LS[1:]))
assert abs(math.log(5) - 1.6) < 0.01 and round(math.exp(5)) == 148
assert abs(math.log(math.exp(-2 * math.sqrt(math.exp(3)))) + 2 * math.exp(1.5)) < 1e-12

ALT = ("Three panels with ln x from 1 to 5. The highest curve in each is the horizontal line at 0. Left: four curves start "
       "at 0 and go down slowly, the lowest to about -6.4. Middle: four straight lines fan out, the lowest to -20. Right: "
       "two curves bend down faster and faster, the lower one to about -24.")


@figure("n23-asxp-scale", size=(FULL, 2.2), aspect="auto", alt=ALT, panels=3, share=False)
def scale(*panels):
    for c, (g, count), low, ticks, place in zip(panels, SCALES, (-7, -21.5, -26), ([-6, -4, -2, 0], [-20, -15, -10, -5, 0],
                                                [-24, -16, -8, 0]), (5, 5, 5)):
        c.axes(1, 5.6, low, 0, xlabel=r"\ln x", ylabel="", xticks=[1, 3, 5], yticks=ticks, over=0.03 * -low, zero="",
               origin=(1, low))
        for n in range(count):
            c.polyline([(L, -n * g(L)) for L in LS], color=f"series{n % 3 + 1}", width=1.0)
            c.label((place, -n * g(place)), str(n), pos="right", size="scriptsize", color=f"series{n % 3 + 1}", gap=3)
