"""P1, Chapter 7, fig:jd-bivariate-normal-contours. Level curves of the standard bivariate normal density.

For rho in (-0.6, 0, 0.8), the ellipses x^2 - 2 rho x y + y^2 = (1 - rho^2) c with c = -2 log(1 - q) for
q = 0.25, 0.5, 0.75, 0.95, which enclose the probabilities q. Each ellipse is the image of the circle x^2 + w^2 = c
under (x, w) -> (x, rho x + sqrt(1 - rho^2) w). The dashed line is y = rho x, through the points of vertical tangent.
The program checks the quadratic form on the ellipses, the vertical tangents and, by a grid sum of the density,
the probability inside the ellipse for q = 0.5.
"""

import math

from mhb.figlib import FULL, figure, style, tint

RHOS = [-0.6, 0.0, 0.8]
QS = [0.25, 0.5, 0.75, 0.95]
CS = [-2 * math.log(1 - q) for q in QS]


def ellipse(rho, c, n=181):
    s = math.sqrt(1 - rho * rho)
    out = []
    for i in range(n):
        t = 2 * math.pi * i / (n - 1)
        x, w = math.sqrt(c) * math.cos(t), math.sqrt(c) * math.sin(t)
        out.append((x, rho * x + s * w))
    return out


for rho in RHOS:
    for c in CS:
        for x, y in ellipse(rho, c, 37):
            assert abs(x * x - 2 * rho * x * y + y * y - (1 - rho * rho) * c) < 1e-9
        xmax = max(x for x, _ in ellipse(rho, c, 3601))
        ymax_at = max(ellipse(rho, c, 3601), key=lambda p: p[0])[1]
        assert abs(ymax_at - rho * xmax) < 1e-2


def density(rho, x, y):
    s2 = 1 - rho * rho
    return math.exp(-(x * x - 2 * rho * x * y + y * y) / (2 * s2)) / (2 * math.pi * math.sqrt(s2))


rho, c, h = 0.8, CS[1], 0.02
inside = sum(density(rho, -4 + (i + 0.5) * h, -4 + (j + 0.5) * h) * h * h for i in range(400) for j in range(400)
             if (lambda x, y: x * x - 2 * rho * x * y + y * y <= (1 - rho * rho) * c)(-4 + (i + 0.5) * h,
                                                                                    -4 + (j + 0.5) * h))
assert abs(inside - 0.5) < 5e-3

ALT = ("Three square panels, each with four nested ellipses around the origin and a dashed line through it. (a) For "
       "rho = -0.6 the ellipses are long along the falling diagonal. (b) For rho = 0 they are circles. (c) For "
       "rho = 0.8 they are long and thin along the rising diagonal.")


@figure("p1-bivariate-normal-contours", size=(FULL, 1.95), panels=3, alt=ALT)
def contours(*cs):
    for cv, rho in zip(cs, RHOS):
        cv.view(-3, 3, -3, 3)
        cv.polygon([(-3, -3), (3, -3), (3, 3), (-3, 3)], color="muted", width=style.GRID)
        for c, k in zip(reversed(CS), (0.9, 0.78, 0.64, 0.5)):
            cv.polygon(ellipse(rho, c), fill=tint("accent", k), color="accent", width=style.VECTOR)
        cv.segment((-3, -3 * rho), (3, 3 * rho), color="ink", width=style.VECTOR, dash="dashed")
        cv.caption = rf"$\rho = {rho:g}$"
