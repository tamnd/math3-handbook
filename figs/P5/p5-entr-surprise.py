"""P5, Chapter 1, fig:entr-surprise. The surprise log(1/p) as a function of p, and three rectangles.

The rectangle with the corners (0, 0) and (p, log(1/p)) has the area p log(1/p), which a letter with the chance p adds
to the entropy. The program checks the three areas 3/8, 1/2 and 0.137.
"""

from math import isclose, log2

import numpy as np

from mhb.figlib import FULL, figure


def s(p):
    return log2(1 / p)


assert isclose(s(1 / 8) / 8, 3 / 8) and isclose(s(1 / 2) / 2, 1 / 2) and isclose(0.9 * s(0.9), 0.137, abs_tol=5e-4)

ALT = ("The falling curve log(1/p) for p from about 0.09 to 1, where it is 0. Three rectangles have one corner at the "
       "origin and the other corner on the curve: a tall one with width 1/8 and height 3, one with width 1/2 and "
       "height 1, and a flat one with width 0.9.")


@figure("p5-entr-surprise", size=(0.9 * FULL, 2.5), aspect="auto", alt=ALT)
def surprise(c):
    c.axes(0, 1, 0, 3.5, xlabel="p", ylabel=r"\log(1/p)", xticks=[1 / 8, 1 / 2, 0.9, 1], yticks=[1, 2, 3],
           xticklabels=[r"\tfrac18", r"\tfrac12", "0.9", "1"], over=0.06)
    for p, k in ((0.9, 0.7), (1 / 2, 0.8), (1 / 8, 0.9)):
        c.region([(0, 0), (p, 0), (p, s(p)), (0, s(p))], k=k)
    for p in (1 / 8, 1 / 2, 0.9):   # the whole outlines, over the three tints
        c.path([(0, s(p)), (p, s(p)), (p, 0)], color="ink", width=0.6)
    c.curve([(p, s(p)) for p in np.geomspace(0.088, 1, 160)])
    for p in (1 / 8, 1 / 2, 0.9):
        c.point((p, s(p)))
    c.label((1 / 8, 3), r"\tfrac18 \cdot 3 = \tfrac38", pos="right", gap=7)
    c.label((1 / 2, 1), r"\tfrac12 \cdot 1 = \tfrac12", pos="above right", gap=4)
    c.label((0.9, s(0.9)), r"0.9 \cdot 0.152 = 0.137", pos="above", gap=17)
    c.construction((0.9, s(0.9) + 0.08), (0.9, s(0.9) + 0.36))
