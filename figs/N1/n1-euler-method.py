"""N1, Chapter 17, fig:ode-euler-method. Euler polygons for y' = y, y(0) = 1 on [0, 2].

With the step h, Euler's method gives y_k = (1 + h)^k at x_k = k h. The figure draws the polygons for
h = 0.5, 0.25 and 0.1 and e^x in colour. The method: the program runs the Euler step y_{k+1} = y_k + h f(x_k, y_k)
with f(x, y) = y, checks y_k = (1 + h)^k, checks the end values 5.06, 5.96 and 6.73 against e^2 = 7.39, and
checks that each vertex lies below e^x, as 1 + h < e^h.
"""

import math

from mhb.figlib import WIDE, figure, style

HS = (0.5, 0.25, 0.1)


def euler(h, n):
    pts, y = [(0.0, 1.0)], 1.0
    for k in range(n):
        y = y + h * y
        pts.append(((k + 1) * h, y))
    return pts


POLY = {h: euler(h, round(2 / h)) for h in HS}
for h, pts in POLY.items():
    for k, (x, y) in enumerate(pts):
        assert abs(y - (1 + h) ** k) < 1e-12 * y
        assert k == 0 or y < math.exp(x)
assert [round(POLY[h][-1][1], 2) for h in HS] == [5.06, 5.96, 6.73] and round(math.exp(2), 2) == 7.39

ALT = ("The curve e^x rises from 1 to 7.39 on [0, 2]. Three polygons start at (0, 1) under it. The one with "
       "steps of 0.5 has 4 straight pieces and ends at 5.06; the one with steps of 0.25 ends at 5.96; the one "
       "with steps of 0.1 ends at 6.73, closest to the curve.")


@figure("n1-euler-method", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def euler_method(c):
    x0, x1, y0, y1 = 0, 2, 0, 7.8
    c.view(x0, x1 + 0.45, y0, y1 + 0.3)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4, 5, 6, 7])
    dashes = {0.5: "solid", 0.25: "dashed", 0.1: "dotted"}
    for h in HS:
        pts = POLY[h]
        c.polyline(pts, color="ink", width=style.VECTOR, dash=dashes[h])
        if h != 0.1:
            c.points(pts, r=1.3)
        c.label(pts[-1], f"{pts[-1][1]:.2f}", pos="right", size="footnotesize")
    c.function(math.exp, x0, x1, n=200, color="accent", width=style.CURVE)
    c.label((2, math.exp(2)), "e^2 = 7.39", pos="right", color="accent", size="footnotesize")
