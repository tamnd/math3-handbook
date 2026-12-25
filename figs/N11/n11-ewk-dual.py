"""N11, Chapter 3, fig:ewk-dual. A charge of density 1 on the unit sphere inside a grounded sphere of radius 2.

The potential is 1/2 for r < 1 and 1/r - 1/2 for 1 < r < 2. The program checks that it is continuous, that it is 0
at r = 2, that the slope jumps by -1 at r = 1, and that the flux through each sphere of radius r > 1 is the total
charge 4 pi.
"""

import math

from mhb.figlib import FULL, figure


def u(r):
    return 0.5 if r < 1 else 1 / r - 0.5


def du(r):
    return 0.0 if r < 1 else -1 / r ** 2


assert u(1) == 0.5 and u(2) == 0 and du(1) == -1
assert all(abs(-du(r) * 4 * math.pi * r * r - 4 * math.pi) < 1e-9 for r in (1.2, 1.7, 2))

ALT = ("Three panels. (a) Two circles with the same center and the radii 1 and 2. Arrows point outward between them "
       "and become shorter, and there are none in the inner circle. (b) The potential is 0.5 up to r = 1 and then "
       "falls to 0 at r = 2, with a corner at r = 1. (c) The slope is 0 up to r = 1, jumps to -1, and rises to -0.25"
       " at r = 2.")


@figure("n11-ewk-dual", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    one.aspect = "equal"
    one.circle((0, 0), 2, color="ink", width=1.2)
    one.circle((0, 0), 1, color="accent", width=1.6)
    for i in range(12):
        t = 2 * math.pi * i / 12
        for r in (1.06, 1.55):
            q = r + 0.4 / r ** 2
            one.arrow((r * math.cos(t), r * math.sin(t)), (q * math.cos(t), q * math.sin(t)), color="muted", width=0.7)
    one.label((0, 0), r"\nabla u = 0", pos="center", size="footnotesize")
    rs = [1 + i / 60 for i in range(61)]
    two.axes(0, 2, 0, 0.62, xlabel="r", ylabel="u", xticks=[1, 2], yticks=[0.5], over=0.15)
    two.segment((1, 0), (1, 0.5), color="muted", width=0.5, dash="dotted")
    two.path([(0, 0.5)] + [(r, u(r)) for r in rs], color="accent", width=1.4)
    three.axes(0, 2, -1.1, 0.12, xlabel=None, ylabel="u_r", xticks=[2], yticks=[-1], over=0.12, bare=("x2",))
    three.label((2.12, 0), "r", pos="right", gap=2)
    three.label((2, 0), "2", pos="below", size="footnotesize", gap=2.6)
    three.label((1, 0), "1", pos="above", size="footnotesize", gap=2.6)
    three.segment((0, 0), (1, 0), color="accent", width=1.6)
    three.segment((1, 0), (1, -1), color="muted", width=0.5, dash="dotted")
    three.path([(r, du(r)) for r in rs], color="accent", width=1.6)
    three.point((1, 0), color="accent", hollow=True, r=1.5)
    three.point((1, -1), color="accent", hollow=True, r=1.5)
