"""C3, Chapter 2, fig:bks-backward-forward. Backward and forward error in one picture.

A schematic: on the left the space of data with x and the nearby x + Delta x, on the right the space of results
with the exact y = f(x) and the computed y-hat. The algorithm takes x to y-hat (dashed), the exact map f takes x
to y and x + Delta x to y-hat. The backward error is the distance from x to x + Delta x, the forward error the
distance from y to y-hat. The program checks that the two marked points of each side lie inside the ovals."""

import math

from mhb.figlib import WIDE, figure

X, XD = (0.0, 0.0), (0.55, -0.45)
Y, YH = (5.0, 0.35), (5.5, -0.45)
OVALS = [((0.2, -0.2), 1.3, 0.9), ((5.2, -0.05), 1.3, 0.9)]
for (cx, cy), a, b in OVALS:
    for p in (X, XD, Y, YH):
        if abs(p[0] - cx) < 2:
            assert ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < 1, p

ALT = ("Two ovals, data on the left and results on the right. In the left oval are the points x and x plus Delta x; "
       "in the right oval the points y = f(x) and y hat. A solid arrow f goes from x to y, a solid arrow f from "
       "x plus Delta x to y hat, and a dashed accent arrow, the algorithm, from x to y hat. A brace marks the "
       "backward error between x and x plus Delta x, and another the forward error between y and y hat.")


@figure("c3-bks-backward-forward", size=(WIDE, 1.9), aspect="equal", alt=ALT)
def backward_forward(c):
    for (cx, cy), a, b in OVALS:
        c.polygon([(cx + a * math.cos(t), cy + b * math.sin(t)) for t in [2 * math.pi * k / 100 for k in range(100)]],
                  color="muted", width=0.5)
    c.text((0.2, 0.75), "data", pos="above", size="footnotesize", color="muted")
    c.text((5.2, 0.9), "results", pos="above", size="footnotesize", color="muted")
    c.point(X, r"x", pos="left")
    c.point(XD, r"x + \Delta x", pos="below left")
    c.point(Y, r"y = f(x)", pos="above right")
    c.point(YH, r"\hat y", pos="below right")
    c.arrow((0.1, 0.05), (4.88, 0.35))
    c.label((2.5, 0.2), "f", pos="above", gap=2)
    c.arrow((0.65, -0.47), (5.38, -0.47))
    c.label((3.0, -0.47), "f", pos="below", gap=2)
    c.arrow((0.1, -0.02), (5.4, -0.4), color="accent", dash="dashed")
    c.text((3.4, -0.3), "algorithm", pos="above", size="footnotesize", color="accent", gap=1)
    c.segment(X, XD, color="ink", width=0.5, dash="dotted")
    c.segment(Y, YH, color="ink", width=0.5, dash="dotted")
    c.text((0.25, -1.1), "backward error", pos="below", size="footnotesize")
    c.text((6.5, -0.05), "forward error", pos="right", size="footnotesize")
