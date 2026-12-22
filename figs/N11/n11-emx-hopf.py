"""N11, Chapter 5, fig:emx-hopf. The ball that touches the boundary, and the comparison function of Hopf's lemma.

h(r) = exp(-k r^2) - exp(-k R^2) with R = 1, divided by h(1/2), for k = 2, 4, 8. The program checks that h is 0 for
r = 1 with the slope -2k exp(-k), and that h is convex along the radius for 1/2 <= r <= 1. It also checks that the
drawn ball lies above the drawn boundary curve and touches it at one point.
"""

import math

from mhb.figlib import FULL, figure

KS = (2, 4, 8)


def h(k, r):
    return math.exp(-k * r * r) - math.exp(-k)


for k in KS:
    assert abs(h(k, 1)) < 1e-15
    assert abs((h(k, 1 - 1e-6) - h(k, 1)) / 1e-6 - 2 * k * math.exp(-k)) < 1e-4
    for i in range(101):
        r = 0.5 + i / 200
        assert (4 * k * k * r * r - 2 * k) >= -1e-12   # the sign of h''


def curve(x):
    """The boundary: a graph with its lowest curvature at x = 0, where the unit circle around (0, 1) touches it."""
    return 0.32 * x * x - 0.05 * x ** 3


for i in range(-1000, 1001):
    x = i / 1000
    low = 1 - math.sqrt(1 - x * x)
    assert low >= curve(x) - 1e-12 and (i == 0 or low > curve(x))

ALT = ("(a) A region above a curved boundary. A circle inside it touches the boundary at one point x_0. A smaller "
       "circle with the same center and half the radius is drawn, and the ring between the two is shaded. An arrow at"
       " x_0 points out of the region. (b) Three falling curves over the radius from 0 to 1. All have the value 1 at "
       "one half and the value 0 at 1. They bend more for larger k.")


@figure("n11-emx-hopf", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", ratios=[1.15, 1],
        alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-1.75, 1.75, -0.55, 2.2)
    circle = [(math.cos(t * math.pi / 60), 1 + math.sin(t * math.pi / 60)) for t in range(121)]
    small = [(x / 2, 1 + (y - 1) / 2) for x, y in circle]
    one.polygon(circle, fill="light!45", color="light!45", width=0.2, layer=0)
    one.polygon(small, fill="white", color="white", width=0.2, layer=1)
    one.path(circle, color="ink", width=1.0)
    one.path(small, color="ink", width=0.8, dash="dashed")
    one.path([(-1.7 + 3.4 * i / 80, curve(-1.7 + 3.4 * i / 80)) for i in range(81)], color="accent", width=1.6)
    one.arrow((0, 0), (0, -0.5), color="ink", width=0.9)
    one.segment((0, 1), (math.cos(0.5), 1 + math.sin(0.5)), color="muted", width=0.8)
    one.point((0, 0), color="accent", r=2)
    one.point((0, 1), color="ink", r=1.6)
    one.label((0, 1), "y", pos="below left", size="footnotesize", gap=2)
    one.label((0.27, 1.17), "R", pos="above", size="footnotesize", gap=2)
    one.label((0.03, 0), "x_0", pos="below right", size="footnotesize", gap=3)
    one.label((0, -0.4), r"\nu", pos="left", size="footnotesize", gap=3)
    one.label((-1.45, 1.75), "U", pos="center", size="footnotesize")
    two.axes(0, 1, 0, 3, xlabel="|x|", ylabel="h", xticks=[0.5, 1], yticks=[1, 2, 3],
             xticklabels=[r"\tfrac R2", "R"], over=0.06)
    two.segment((0.5, 0), (0.5, 3), color="muted", width=0.5, dash="dotted")
    for k, color, width in zip(KS, ("muted", "ink", "accent"), (1.2, 1.2, 1.5)):
        pts = [(i / 200, h(k, i / 200) / h(k, 0.5)) for i in range(201)]
        two.path([p for p in pts if p[1] <= 3], color=color, width=width)
    for k, r in ((2, 0.14), (4, 0.2), (8, 0.36)):
        two.label((r, h(k, r) / h(k, 0.5)), f"k = {k}", pos="right" if k == 8 else "below left" if k == 2 else "above right",
                  size="footnotesize", gap=3)
