"""G13, Chapter 4, fig:fpr-square. The universal property of the fibre product, with the morphism h as a dashed arrow."""

import numpy as np

from mhb.figlib import FULL, figure

T, P, X, Y, S = (np.array(v, float) for v in ((-3.0, 1.5), (0, 0), (0, -2.2), (3.4, 0), (3.4, -2.2)))

ALT = ("A square of arrows. The fibre product of X and Y over S is at the top left, with the arrow p down to X and the arrow q to "
       "Y at the right. The arrows f from X and g from Y go to S. From an object T further up and left there are the arrows a to "
       "X and b to Y, and a dashed arrow h to the fibre product.")


def arc(p, q, side):
    """The points of a bent arrow from p to q. The bend is the fraction side of the length."""
    d = q - p
    m = (p + q) / 2 + side * np.array([-d[1], d[0]])
    return [(1 - s) ** 2 * p + 2 * s * (1 - s) * m + s * s * q for s in np.linspace(0, 1, 40)]


@figure("g13-fpr-square", size=(FULL, 2.4), alt=ALT)
def square(c):
    c.label(P, r"X \times_S Y", pos="center")
    for v, name in ((T, "T"), (X, "X"), (Y, "Y"), (S, "S")):
        c.label(v, name, pos="center")
    c.arrow((0, -0.32), (0, -1.88), width=0.7)
    c.arrow((0.6, 0), (3.12, 0), width=0.7)
    c.arrow((3.4, -0.32), (3.4, -1.88), width=0.7)
    c.arrow((0.3, -2.2), (3.12, -2.2), width=0.7)
    c.arrow((-2.72, 1.36), (-0.6, 0.3), color="accent", width=0.9, dash="dashed")
    c.path(arc(np.array([-2.7, 1.55]), np.array([3.25, 0.32]), 0.14), width=0.7, arrow="->")
    c.path(arc(np.array([-2.95, 1.2]), np.array([-0.3, -2.1]), -0.14), width=0.7, arrow="->")
    c.label((0, -1.1), "p", pos="right", gap=4)
    c.label((1.95, 0), "q", pos="below", gap=4)
    c.label((3.4, -1.1), "g", pos="right", gap=4)
    c.label((1.7, -2.2), "f", pos="below", gap=4)
    c.label((-1.6, 0.8), "h", pos="below left", gap=3, color="accent")
    c.label((0.6, 1.42), "b", pos="above", gap=4)
    c.label((-2.07, -0.75), "a", pos="left", gap=4)
