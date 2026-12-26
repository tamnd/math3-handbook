"""A2, Chapter 14, fig:nla-backward-error. The forward error and the backward error of a computed answer.

The left oval stands for the inputs and the right oval for the outputs. The exact map f takes x to y = f(x). The
algorithm returns y-hat, which is not f(x). The backward error asks for the nearest input x-hat with f(x-hat) = y-hat;
the forward error is the distance from y to y-hat. The program places the points and checks that the arrows from x and
from x-hat land on y and y-hat, inside their ovals.
"""

import math

from mhb.figlib import FULL, figure, style, tint

LEFT, RIGHT, R = (0.0, 0.0), (5.0, 0.0), 1.3
X, XH = (-0.15, 0.45), (0.35, -0.2)
Y, YH = (4.75, 0.55), (5.45, -0.45)


def inside(p, c):
    return math.dist(p, c) < R


assert all(inside(p, LEFT) for p in (X, XH)) and all(inside(p, RIGHT) for p in (Y, YH))
assert math.dist(X, XH) < math.dist(Y, YH)                 # a small backward error, a larger forward error

ALT = ("Two shaded discs side by side, the inputs on the left and the outputs on the right. In the left disc two "
       "close points x and x-hat; in the right disc two points y and y-hat a little further apart. A solid arrow f "
       "goes from x to y, a coloured arrow, the algorithm, goes from x to y-hat, and a black arrow f goes from x-hat "
       "to y-hat. A thin line leads from the gap between x and x-hat to the words backward error, and another from "
       "the gap between y and y-hat to the words forward error.")


@figure("a2-nla-backward-error", size=(FULL, 1.75), alt=ALT)
def backward_error(c):
    for ctr, name in [(LEFT, "inputs"), (RIGHT, "outputs")]:
        c.circle(ctr, R, fill=tint("accent", 0.9), color="muted", width=style.CONSTR)
        c.text((ctr[0], ctr[1] - R), name, pos="below", size="footnotesize")
    c.arrow(X, Y, color="ink", label="f", pos="above", at=0.5)
    c.arrow(X, YH, color="accent", width=style.CONSTR, label=r"\text{algorithm}", pos="above", at=0.54)
    c.arrow(XH, YH, color="ink", label="f", pos="below", at=0.5)
    for p, t, pos in [(X, "x", "above left"), (XH, r"\hat{x}", "below left"), (Y, "y", "above right"),
                      (YH, r"\hat{y}", "below right")]:
        c.point(p, label=t, pos=pos)
    c.text((-1.55, 0.1), "backward error", pos="left", size="footnotesize")
    c.segment((-1.5, 0.1), ((X[0] + XH[0]) / 2, (X[1] + XH[1]) / 2), color="muted", width=style.CTRL)
    c.text((6.55, 0.05), "forward error", pos="right", size="footnotesize")
    c.segment((6.5, 0.05), ((Y[0] + YH[0]) / 2, (Y[1] + YH[1]) / 2), color="muted", width=style.CTRL)
