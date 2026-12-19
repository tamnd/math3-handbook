"""C1, Chapter 1, fig:flp-error-model. Forward error, backward error and the condition number in one picture.

The data x sits in the space of data on the left and the result f(x) in the space of results on the right. The
algorithm gives y-hat instead of f(x). The backward error asks for the data x-hat with f(x-hat) = y-hat, the forward
error is the distance from f(x) to y-hat, and the condition number of f says how far the right side can move when
the left side moves. The program places the points, draws the two ovals as polygons, and checks that each point lies
inside its oval.
"""

import math

from mhb.figlib import FULL, figure, style, tint


def oval(cx, cy, a, b, n=120):
    return [(cx + a * math.cos(2 * math.pi * k / n), cy + b * math.sin(2 * math.pi * k / n)) for k in range(n)]


def inside(p, cx, cy, a, b):
    return ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < 1


L, R = (1.6, 1.1, 1.45, 1.0), (7.4, 1.1, 1.45, 1.0)
X, XH = (1.1, 0.75), (1.9, 1.5)
Y, YH = (6.8, 0.6), (8.0, 1.6)
assert all(inside(p, *L) for p in (X, XH)) and all(inside(p, *R) for p in (Y, YH))

ALT = ("Two ovals, the data on the left and the results on the right. In the left oval are the points x and x-hat, "
       "joined by a short brace marked backward error. In the right oval are f(x) and y-hat, joined by a brace marked "
       "forward error. A solid arrow f goes from x to f(x), a second solid arrow f goes from x-hat to y-hat, and a "
       "dashed accent arrow, the computed f-hat, goes from x to y-hat.")


@figure("c1-flp-error-model", size=(FULL, 1.9), alt=ALT)
def error_model(c):
    for cx, cy, a, b in (L, R):
        c.polygon(oval(cx, cy, a, b), fill=tint("accent", 0.92), color="muted", width=style.CONSTR)
    c.text((L[0], L[1] - L[3] - 0.02), "data", pos="below", size="footnotesize", color="muted")
    c.text((R[0], R[1] - R[3] - 0.02), "results", pos="below", size="footnotesize", color="muted")
    c.point(X, "x", pos="below left")
    c.point(XH, r"\hat{x}", pos="above left")
    c.point(Y, "f(x)", pos="below right")
    c.point(YH)
    c.label(YH, r"\hat{y} = f(\hat{x})", pos="above right", halo=True)
    c.arrow((X[0] + 0.15, X[1] - 0.02), (Y[0] - 0.15, Y[1]), label="f", at=0.5, pos="below")
    c.arrow((XH[0] + 0.15, XH[1] + 0.02), (YH[0] - 0.15, YH[1]), label="f", at=0.5, pos="above")
    c.arrow((X[0] + 0.15, X[1] + 0.03), (YH[0] - 0.15, YH[1] - 0.05), color="accent", dash="dashed",
            label=r"\hat{f}", at=0.62, pos="below right")
    c.segment(X, XH, color="ink", width=style.CONSTR, dash="dotted")
    c.segment(Y, YH, color="ink", width=style.CONSTR, dash="dotted")
    c.label(((X[0] + XH[0]) / 2 - 0.1, (X[1] + XH[1]) / 2), r"\text{backward}", pos="left", size="footnotesize")
    c.label(((Y[0] + YH[0]) / 2 + 0.1, (Y[1] + YH[1]) / 2), r"\text{forward}", pos="right", size="footnotesize")
