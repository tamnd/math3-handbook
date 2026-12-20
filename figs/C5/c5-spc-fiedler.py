"""C5, Chapter 9, fig:spc-fiedler. The 34 entries of the Fiedler vector of the Laplacian L of the karate club, with
the sign fixed so that member 1 is negative, in increasing order. Discs for the club of the instructor, squares for
the club of the officer, rings for members 3 and 9. The program checks 15 negative and 19 positive entries, the
least entry -0.4228 at member 17, and the entries 0.0232 and 0.0516 of members 3 and 9."""

import numpy as np

from _spc import from_edges, karate, laplacian, smallest, square
from mhb.figlib import FULL, figure

E, HI = karate()
W = from_edges(34, E)
_, U = smallest(laplacian(W))
F = U[:, 1] if U[0, 1] < 0 else -U[:, 1]
ORDER = np.argsort(F, kind="stable")
assert (F < 0).sum() == 15 and (F > 0).sum() == 19
assert ORDER[0] + 1 == 17 and round(F[16], 4) == -0.4228
assert [round(F[2], 4), round(F[8], 4)] == [0.0232, 0.0516]
assert ((F < 0) == HI).sum() == 32
assert int(np.argmax(F)) + 1 == 27 and round(F.max(), 2) == 0.19

ALT = ("A plot of 34 marks rising from left to right, from about -0.42 to about 0.19, with a horizontal line at "
       "zero. The first 15 marks lie below zero and are all dots. Of the 19 marks above zero, 17 are squares and "
       "two are dots with rings, close above zero.")


# data units of y per data unit of x on the page, for true squares, measured on the drawing: 35 units of x take
# about 720 of 800 pixels and 0.7 units of y about 255
HX = (0.7 / 255) / (35 / 720)


@figure("c5-spc-fiedler", size=(FULL, 2.2), aspect="auto", alt=ALT)
def fiedler(c):
    c.axes(0, 35, -0.45, 0.25, xlabel="j", ylabel="f", xticks=[1, 10, 20, 30, 34], yticks=[-0.4, -0.2, 0, 0.2],
           origin=(0, -0.45), zero="", over=0.03)
    c.segment((0, 0), (35, 0), color="muted", width=0.4)
    for r, i in enumerate(ORDER):
        p = (r + 1, F[i])
        col = "accent" if F[i] < 0 else "muted"
        if i in (2, 8):
            c.point(p, color="ink", hollow=True, r=4.8)
        if HI[i]:
            c.point(p, color=col, r=2.4)
        else:
            square(c, p, 0.25, col, hy=0.25 * HX)
    lo = int(ORDER[0])
    c.label((1, F[lo]), f"{F[lo]:.4f}", pos="right", size="scriptsize", gap=4)
