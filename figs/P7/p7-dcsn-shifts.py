"""P7, Chapter 2, fig:dcsn-shifts. The likelihood of a location parameter for a sample and for the shifted sample.

The errors have the density exp(-|t|)/2. The program computes the Pitman estimate, the center of mass of the
likelihood, by a fine sum, and checks that it moves by the shift.
"""

import numpy as np

from mhb.figlib import WIDE, figure

XS = np.array([-0.9, 0.1, 0.7, 2.2, 2.6])
SHIFT = 5.0
TH = np.linspace(-12, 18, 60001)


def likelihood(x):
    return np.exp(-np.abs(x[None, :] - TH[:, None]).sum(axis=1)) / 32


def pitman(x):
    w = likelihood(x)
    return float(np.sum(TH * w) / np.sum(w))


FIRST, SECOND = pitman(XS), pitman(XS + SHIFT)
assert abs(SECOND - FIRST - SHIFT) < 1e-6
assert abs(FIRST - np.median(XS)) > 0.05 and abs(FIRST - XS.mean()) > 0.02
TOP = float(likelihood(XS).max())

ALT = ("An axis for the location with two groups of five points, the second one moved by 5 to the right. Over each group "
       "there is the same curve with a sharp top, and a vertical line at its center of mass.")


@figure("p7-dcsn-shifts", size=(WIDE, 1.8), aspect="auto", alt=ALT)
def shifts(c):
    c.axes(-2.5, 9, 0, 1.1, xlabel="\\theta", ylabel="", xticks=[5], yticks=(), over=0.1)
    for x, m, col, dash in ((XS, FIRST, "accent", "solid"), (XS + SHIFT, SECOND, "ink", "dashed")):
        y = likelihood(x) / TOP
        keep = (TH > m - 3.2) & (TH < m + 3.2)
        c.curve(list(zip(TH[keep][::40].tolist(), y[keep][::40].tolist())), color=col, dash=dash)
        c.segment((m, 0), (m, float(np.interp(m, TH, y))), color=col, width=0.8)
        for v in x:
            c.point((float(v), 0), color=col, r=1.8)
    c.label((FIRST, 1.0), "x", pos="above right", color="accent")
    c.label((SECOND, 1.0), "x + 5 \\cdot \\mathbf{1}", pos="above right")
