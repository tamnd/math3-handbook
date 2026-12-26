"""N12, Chapter 7, fig:krel-split. The split of the Coulomb potential in ex:krel-hydrogen.

(a) V = -1/r split at r = 1 into V_1 = V on r < 1, drawn down to -4, and the bounded rest V_2 = V on r >= 1, with
|V_2| <= 1. (b) The integrand |V_1|^2 4 pi r^2 of ||V_1||_2^2 in polar coordinates, which is the constant 4 pi on
(0, 1) and 0 after; the shaded area is ||V_1||_2^2 = 4 pi. The program checks the area and the bound of V_2.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = np.linspace(1e-6, 1, 100001)
AREA = np.trapezoid((1 / R) ** 2 * 4 * np.pi * R ** 2, R)
assert abs(AREA - 4 * np.pi) < 1e-4
assert np.max(1 / np.linspace(1, 50, 1000)) <= 1
FOURPI = 4 * np.pi

ALT = ("Two panels. Left: against r from 0 to 4, the curve -1/r, drawn in one colour on r < 1, where it falls to "
       "-4 near 0, and in a second colour on r >= 1, where it stays between -1 and 0. Right: a shaded rectangle "
       "of height 4 pi = 12.6 over 0 < r < 1, and the value 0 for r > 1.")


@figure("n12-krel-split", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def split(a, b):
    a.axes(0, 4, -4, 0.5, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[-4, -2, -1, 0], origin=(0, -4))
    a.segment((0, 0), (4, 0), color="muted", width=0.4)
    a.function(lambda r: -1 / r, 0.25, 1, n=200, color="series1")
    a.function(lambda r: -1 / r, 1, 4, n=200, color="series2")
    a.segment((1, -1), (1, 0), color="muted", width=0.4, dash="dashed")
    a.label((0.3, -3.3), "V_1", pos="right", size="scriptsize", color="series1")
    a.label((2.5, -0.4), "V_2", pos="below", size="scriptsize", color="series2")
    b.axes(0, 2, 0, 14, xlabel="r", ylabel="", xticks=[1, 2], yticks=[FOURPI], yticklabels=["4\\pi"])
    b.region([(0, 0), (1, 0), (1, FOURPI), (0, FOURPI)], color="series1")
    b.segment((0, FOURPI), (1, FOURPI), color="series1", width=1.2)
    b.segment((1, 0), (2, 0), color="series1", width=1.2)
    b.label((0.5, FOURPI / 2), "\\lVert V_1 \\rVert_2^2 = 4\\pi", pos="center", size="scriptsize")
    a.caption = r"$V_1$ and $V_2$"
    b.caption = r"$|V_1|^2 \, 4\pi r^2$"
