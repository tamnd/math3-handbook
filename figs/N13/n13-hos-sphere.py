"""N13, Chapter 10, fig:hos-sphere. The unit circle with the two caps that are normal to xi, and the transform of its measure.

The transform is 2 pi J_0(2 pi s) with s = |xi|. The program computes J_0 by the trapezoidal rule and checks the main term
2 s^(-1/2) cos(2 pi s - pi/4) and the bound 2 s^(-1/2).
"""

import math

from mhb.figlib import FULL, figure

M = 128


def transform(s):
    return 2 * math.pi / M * sum(math.cos(2 * math.pi * s * math.sin(2 * math.pi * j / M)) for j in range(M))


for i in range(100, 601):
    s = i / 100
    main = 2 * s ** -0.5 * math.cos(2 * math.pi * s - math.pi / 4)
    assert abs(transform(s) - main) <= 0.05 * s ** -1.5 and abs(transform(s)) <= 2 * s ** -0.5
assert abs(transform(0) - 2 * math.pi) < 1e-12

ANGLE = 35
ALT = ("Left: a circle and an arrow xi from the center to the upper right. The arc around the point where the arrow leaves the circle "
       "and the arc on the opposite side are thick. Right: a wave over |xi| from 0 to 6 that starts at 2 pi and falls slowly between "
       "two dashed curves.")


@figure("n13-hos-sphere", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.7), alt=ALT)
def sphere(left, right):
    left.aspect = "equal"
    left.view(-1.3, 1.75, -1.3, 1.45)
    left.circle((0, 0), 1, color="ink", width=0.8)
    for a in (ANGLE, ANGLE + 180):
        left.arc((0, 0), 1, a - 20, a + 20, color="accent", width=2.6)
    u = (math.cos(math.radians(ANGLE)), math.sin(math.radians(ANGLE)))
    left.path([(-u[0], -u[1]), (0, 0)], color="muted", width=0.7, dash="dashed")
    left.arrow((0, 0), (1.6 * u[0], 1.6 * u[1]), color="ink")
    left.label((1.6 * u[0], 1.6 * u[1]), r"\xi", pos="above left")
    left.point((0, 0), "0", pos="below right")
    left.caption = r"the caps normal to $\xi$"
    right.axes(0, 6, -3.2, 6.6, xlabel=r"|\xi|", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[2 * math.pi], yticklabels=[r"2\pi"],
               zero="0", over=0.3)
    for sign in (1, -1):
        right.path([(s / 100, sign * 2 * (s / 100) ** -0.5) for s in range(40, 601, 5)], color="muted", width=0.8, dash="dashed")
    right.curve([(s / 50, transform(s / 50)) for s in range(301)], color="accent", width=1.3)
    right.caption = r"$\hat\sigma(\xi)$ and $\pm 2|\xi|^{-1/2}$"
