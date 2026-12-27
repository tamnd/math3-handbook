"""P5, Chapter 8, fig:cnvs-coupling. The common part of two laws on five letters.

The bars of the two laws are drawn over each other. The program checks that the common part has the weight 1 - t, that
both remainders have the weight t, and that no letter has a part of both remainders.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

P = np.array([0.10, 0.30, 0.30, 0.20, 0.10])
Q = np.array([0.30, 0.20, 0.10, 0.30, 0.10])
R = np.minimum(P, Q)
T = np.abs(P - Q).sum() / 2
assert np.allclose([P.sum(), Q.sum(), T], [1, 1, 0.3])
assert np.allclose([R.sum(), (P - R).sum(), (Q - R).sum()], [1 - T, T, T]) and np.allclose((P - R) * (Q - R), 0)

ALT = ("Bars over five letters. Over each letter stands a shaded bar for the smaller of the two chances p and q. Over "
       "the letters 2 and 3 a box with the letter p lies on top, and over the letters 1 and 4 a box with the letter "
       "q. Over the letter 5 both chances are equal, and there is no box.")


@figure("p5-cnvs-coupling", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def coupling(c):
    def box(x, low, high, fill, name=""):
        c.polygon([(x - 0.33, low), (x + 0.33, low), (x + 0.33, high), (x - 0.33, high)], fill=fill, width=0.7)
        if name:
            c.label((x, (low + high) / 2), name, pos="center", size="footnotesize")

    for x, (p, q, r) in enumerate(zip(P, Q, R), start=1):
        box(x, 0, r, tint("accent", 0.55))
        if p > r + 1e-9:
            box(x, r, p, "white", "p")
        if q > r + 1e-9:
            box(x, r, q, "white", "q")
    c.axes(0.4, 5.6, 0, 0.32, xlabel="x", ylabel="", xticks=range(1, 6), yticks=[0.1, 0.2, 0.3], origin=(0.4, 0),
           over=0.02, zero="")
