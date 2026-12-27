"""N15, Chapter 7, fig:wprp-loop. The zeros of w^3 = z^2 while z goes once around the unit circle.

The program follows the zeros of the polynomial in small steps of z, always from a zero to the nearest one, and checks
that each angle grows by 4 pi / 3.
"""

import numpy as np

from mhb.figlib import FULL, figure

START = np.exp(2j * np.pi * np.arange(3) / 3)
w, total = START.copy(), np.zeros(3)
for theta in np.linspace(0, 2 * np.pi, 361)[1:]:
    roots = np.roots([1, 0, 0, -np.exp(2j * theta)])
    new = np.array([roots[np.argmin(abs(roots - v))] for v in w])
    total += np.angle(new / w)
    w = new
assert np.allclose(total, 4 * np.pi / 3)
assert np.allclose(w, START[[2, 0, 1]])   # the zero 1 comes to the third place, the second to the first, and so on

ALT = ("Two panels. On the left, the unit circle of the z-plane with a point at 1 and an arrow that goes around once, "
       "counterclockwise. On the right, the unit circle of the w-plane with three points at equal distances. Three "
       "spirals with arrow tips start at these points, and each one goes two thirds of a turn around to the direction "
       "of another point.")


def polar(r, degrees):
    return r * np.cos(np.radians(degrees)), r * np.sin(np.radians(degrees))


@figure("n15-wprp-loop", size=(FULL, 2.5), panels=2, alt=ALT)
def draw(a, b):
    for c, name in ((a, "z"), (b, "w")):
        c.axes(-1.75, 2.1, -1.6, 1.6, xlabel=rf"\operatorname{{Re}} {name}", ylabel=rf"\operatorname{{Im}} {name}",
               xticks=[], yticks=[], over=0.1, zero="")
        c.circle((0, 0), 1, color="ink", width=0.5)
    a.arc((0, 0), 1.25, 5, 350, color="accent", width=1.0, arrow="->")
    a.point((1, 0), color="ink", r=2.2)
    for k, (color, dash) in enumerate((("accent", "solid"), ("ink", "solid"), ("ink", "dashed"))):
        s = np.linspace(0, 1, 61)
        x = 120 * k + 4 + 228 * s
        r = 1.1 + 0.42 * s
        b.curve([polar(p, q) for p, q in zip(r, x)], color=color, width=1.0, dash=dash, arrow="->")
        b.point(polar(1, 120 * k), color=color, r=2.2)
        b.label(polar(1, 120 * k), rf"w_{k + 1}", pos=215 if k == 0 else 120 * k + 180, size="footnotesize", gap=4)
    a.caption = "$z$ goes once around"
    b.caption = "each zero goes $2/3$ of a turn"
