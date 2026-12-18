"""C4, Chapter 2, fig:cvxf-level-sets. The level sets of f(x, y) = (x^2 + kappa y^2)/2 for kappa = 1, 10 and 100.

Each panel draws the ellipses f = c for c = 1/2, 1 and 2, with the semi-axes sqrt(2c) along x and sqrt(2c/kappa)
along y, whose ratio is sqrt(kappa). Here mu = 1 and L = kappa. At the point of the outer ellipse at the angle pi/4
of its parametrization an arrow shows the direction of the gradient (x, kappa y). For kappa = 100 it is almost
vertical: it points across the valley, not along it. The program checks the ratio of the axes and the angle of the
gradient."""

import math

from mhb.figlib import FULL, figure

KAPPAS = (1, 10, 100)
LEVELS = (0.5, 1.0, 2.0)
N = 160


def ellipse(k, c):
    a, b = math.sqrt(2 * c), math.sqrt(2 * c / k)
    assert abs(a / b - math.sqrt(k)) < 1e-12
    return [(a * math.cos(2 * math.pi * i / N), b * math.sin(2 * math.pi * i / N)) for i in range(N)]


def grad_at(k):
    t = math.pi / 4
    p = (2 * math.cos(t), 2 / math.sqrt(k) * math.sin(t))
    g = (p[0], k * p[1])
    n = math.hypot(*g)
    return p, (g[0] / n, g[1] / n)


assert abs(math.degrees(math.atan2(*reversed(grad_at(100)[1]))) - 84.29) < 0.01

ALT = ("Three panels, each with three nested ellipses centred at the origin. In the first they are circles; in the "
       "second they are flattened, about three times as wide as high; in the third they are ten times as wide as high. "
       "A short arrow on each outer curve shows the gradient; in the third panel it points almost straight up.")


@figure("c4-cvxf-level-sets", size=(FULL, 1.9), panels=3, alt=ALT)
def level_sets(*cs):
    for c, k in zip(cs, KAPPAS):
        c.view(-2.3, 2.3, -2.3, 2.3)
        c.segment((-2.2, 0), (2.2, 0), color="muted", width=0.4)
        c.segment((0, -2.2), (0, 2.2), color="muted", width=0.4)
        for lv in LEVELS:
            c.polygon(ellipse(k, lv), color="accent", width=1.0 if lv == 2.0 else 0.7)
        p, u = grad_at(k)
        c.arrow(p, (p[0] + 0.8 * u[0], p[1] + 0.8 * u[1]), color="ink", width=0.8)
        c.point(p, color="ink", r=1.3)
        c.caption = rf"$\kappa = {k}$"
