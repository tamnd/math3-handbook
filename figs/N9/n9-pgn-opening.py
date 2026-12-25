"""N9, Chapter 4, fig:pgn-opening. The field and the level sets of the potential of a point charge.

(a) The plane through a charge in R^3: the circles 4 pi Phi = 1/r = 1/2, 1, 3/2, 2, and arrows of the field, whose
length is proportional to 1/r^2. (b) Phi(r) for n = 2 and n = 3. The program checks by differences that the flux of
grad Phi through a sphere is -1 in both dimensions.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def phi2(r):
    return -math.log(r) / (2 * PI)


def phi3(r):
    return 1 / (4 * PI * r)


for r in (0.5, 1.7):
    h = 1e-5
    assert abs((phi2(r + h) - phi2(r - h)) / (2 * h) * 2 * PI * r + 1) < 1e-8
    assert abs((phi3(r + h) - phi3(r - h)) / (2 * h) * 4 * PI * r * r + 1) < 1e-8
RADII = [1 / (0.5 * k) for k in (1, 2, 3, 4)]
STEPS = [4 * PI * phi3(r) for r in RADII]
assert all(abs(b - a - 0.5) < 1e-12 for a, b in zip(STEPS, STEPS[1:]))

ALT = ("Two panels. Left: a charge at the center of four circles that lie closer together near the charge; arrows "
       "point away from the charge and get shorter with the distance. Right: two falling graphs over r. The graph for "
       "n = 3 stays positive and tends to 0. The graph for n = 2 crosses 0 at r = 1 and goes on falling.")


@figure("n9-pgn-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="equal", alt=ALT)
def opening(a, b):
    a.view(-2.2, 2.2, -2.2, 2.2)
    for r in RADII:
        a.circle((0, 0), r, color="series1", width=0.8)
    for k in range(12):
        t = PI * (k + 0.5) / 6
        for r, turn in ((0.72, 0.0), (1.2, PI / 12), (1.7, 0.0)):
            e = (math.cos(t + turn), math.sin(t + turn))
            s = 0.34 / r ** 2
            a.arrow((r * e[0], r * e[1]), ((r + s) * e[0], (r + s) * e[1]), color="ink", width=0.7)
    a.point((0, 0), color="ink", r=2.0)
    b.aspect = "auto"
    b.axes(0, 4, -0.25, 0.5, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[-0.2, 0.2, 0.4], over=0.1, zero="")
    b.function(phi2, math.exp(-PI), 4, n=300, color="series1", dash="dashed")
    b.function(phi3, 1 / (2 * PI), 4, n=300, color="series2")
    b.label((2.6, phi2(2.6)), "n = 2", pos="below left", size="footnotesize", color="series1", gap=3)
    b.label((2.6, phi3(2.6)), "n = 3", pos="above right", size="footnotesize", color="series2", gap=3)
