"""P5, Chapter 11, fig:ratd-slope. The curve of the coin 0.2 and its tangent with the slope -log 9.

The program checks that the line touches the curve at D = 0.1, that it stays below the curve, and that it meets the
vertical axis at A(s) = 0.570.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def h(a):
    a = np.clip(np.asarray(a, float), 1e-300, 1)
    return -a * np.log2(a) - (1 - a) * np.log2(1 - a)


P, D, S = 0.2, 0.1, float(np.log2(9))
d = P * np.linspace(0, 1, 161) ** 2
R = h(P) - h(d)
A = float(h(P) - h(D) + S * D)
assert np.allclose([S, A, h(P), h(P) - h(D)], [3.1699, 0.56993, 0.7219, 0.2529], atol=5e-5)
assert (R >= A - S * d - 1e-12).all()

ALT = ("A falling curve from the height 0.722 at D = 0 to 0 at D = 0.2. A straight line starts at the height 0.570 on the "
       "vertical axis, touches the curve from below at D = 0.1 with the height 0.253, and reaches the horizontal axis "
       "just before the curve does. Dashed lines lead from the point of contact to both axes.")


@figure("p5-ratd-slope", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def slope(c):
    c.axes(0, 0.23, 0, 0.8, xlabel="D", ylabel="", xticks=[0.1, 0.2], yticks=[0.253, 0.570, 0.722],
           yticklabels=["0.253", "0.570", "0.722"], origin=(0, 0), over=0.03, zero="")
    c.segment((0, h(P) - h(D)), (D, h(P) - h(D)), color="muted", width=0.6, dash="dashed")
    c.segment((D, 0), (D, h(P) - h(D)), color="muted", width=0.6, dash="dashed")
    c.curve(list(zip(d, R)))
    c.segment((0, A), (A / S, 0), color="ink", width=1.0)
    c.point((0, A), color="ink", r=2)
    c.point((D, float(h(P) - h(D))), color="ink", r=2)
    c.label((0.035, float(h(P) - h(0.035))), "R(D)", pos="above right", color="accent", gap=4)
    c.label((0.04, A - 0.04 * S), "A(s) - sD", pos="below left", size="footnotesize", gap=2)
