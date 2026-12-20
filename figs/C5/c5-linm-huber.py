"""C5, Chapter 2, fig:linm-huber. Three losses of a residual r: the squared loss r^2/2, the absolute loss |r| and
the Huber loss with c = 1, which is r^2/2 for |r| <= 1 and |r| - 1/2 beyond. The program checks that the Huber loss
is at most both other losses everywhere on [-3, 3], that it meets r^2/2 on [-1, 1] and runs parallel to |r| at
distance 1/2 beyond, and the values 4.5, 3 and 2.5 at r = 3."""

import numpy as np

from _linm import huber
from mhb.figlib import WIDE, figure

R = np.linspace(-3, 3, 601)
SQ, AB, HU = R * R / 2, np.abs(R), huber(R, 1.0)
assert np.all(HU <= SQ + 1e-15) and np.all(HU <= AB + 1e-15)
inner = np.abs(R) <= 1
assert np.allclose(HU[inner], SQ[inner]) and np.allclose(HU[~inner], AB[~inner] - 0.5)
assert (SQ[-1], AB[-1], HU[-1]) == (4.5, 3.0, 2.5)

ALT = ("Three loss curves over residuals r from -3 to 3. The squared loss r squared over 2 is a parabola that "
       "reaches 4.5 at both ends. The absolute loss is a V with its corner at 0 that reaches 3. The Huber loss "
       "with c = 1 follows the parabola between -1 and 1, marked by dashed lines, and outside them is a straight "
       "line parallel to the V, half a unit below it, reaching 2.5.")


@figure("c5-linm-huber", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def huber_loss(c):
    c.axes(-3.3, 3.3, 0, 4.7, xlabel=r"r", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3, 4],
           origin=(0, 0), zero="0", over=0.2)
    for x in (-1, 1):
        c.segment((x, 0), (x, 4.3), color="muted", width=0.4, dash="dashed")
    c.curve(list(zip(R, SQ)), color="series1", width=1.0)
    c.curve(list(zip(R, AB)), color="series2", width=1.0, dash="dashed")
    c.curve(list(zip(R, HU)), color="series3", width=1.2)
    c.label((-2.9, 4.2), r"r^2/2", pos="right", color="series1", size="footnotesize")
    c.label((-3.0, 3.0), r"|r|", pos="above right", color="series2", size="footnotesize")
    c.label((2.2, 1.7), r"\rho_1(r)", pos="below right", color="series3", size="footnotesize")
