"""N15, Chapter 1, fig:hsev-iterates. The iterates of F(x) = x + x^2.

The program computes the iterates of the polynomial and checks that F^m(x) = x + m x^2 + ... .
"""

import numpy as np

from mhb.figlib import WIDE, figure

MS = (1, 2, 4, 8)


def iterate(x, m):
    for _ in range(m):
        x = x + x * x
    return x


P = np.polynomial.Polynomial([0, 1])
for m in range(1, 7):
    P = P + P * P
    assert np.allclose(P.coef[:3], [0, 1, m])

TOP = 1.0
ALT = ("A square with x from 0 to 0.6 across and values from 0 to 1 upward. A dashed diagonal line starts at 0. Four "
       "curves with the labels m = 1, 2, 4 and 8 start at 0 with the direction of the diagonal and bend upward, the "
       "curve for m = 8 most. The curves for m = 2, 4 and 8 leave the picture at the height 1.")


@figure("n15-hsev-iterates", size=(WIDE, 2.7), alt=ALT, aspect="auto")
def iterates(c):
    c.view(-0.06, 0.74, -0.12, 1.2)
    c.axes(0, 0.62, 0, 1.02, xlabel="x", ylabel="", xticks=(0.2, 0.4, 0.6), yticks=(0.5, 1), zero="0", over=0.05)
    c.segment((0, 0), (0.62, 0.62), color="muted", width=0.7, dash="dashed")
    c.label((0.62, 0.62), "x", pos="right", color="muted", size="footnotesize")
    for k, m in enumerate(MS):
        x = np.linspace(0, 0.62, 900)
        y = iterate(x, m)
        keep = y <= TOP
        x, y = x[keep], y[keep]
        c.curve(np.column_stack([x, y]), color=f"series{k + 1}", width=1.3)
        c.label((x[-1], y[-1]), f"m = {m}", pos="above", color=f"series{k + 1}", size="footnotesize")
    c.segment((0, TOP), (0.66, TOP), color="light", width=0.6)
