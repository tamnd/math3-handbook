"""N5, Chapter 1, fig:hol-conjugate.

The square with corners 1 + 0.5i, 1.6 + 0.5i, 1.6 + 1.1i and 1 + 1.1i, run counterclockwise, and its image under
z -> conj z. The image is the reflected square with corners 1 - 0.5i, 1.6 - 0.5i, 1.6 - 1.1i, 1 - 1.1i, and the same
order of corners runs clockwise. So conjugation turns a small square over; no complex number w gives the map
z -> wz, which keeps the orientation.

The method: the program computes the signed area of both squares by the shoelace formula: +0.36 and -0.36.
"""

from mhb.figlib import FULL, figure

SQ = [1 + 0.5j, 1.6 + 0.5j, 1.6 + 1.1j, 1 + 1.1j]
IM = [z.conjugate() for z in SQ]


def area(ps):
    return sum((ps[i].real * ps[(i + 1) % 4].imag - ps[(i + 1) % 4].real * ps[i].imag) for i in range(4)) / 2


assert round(area(SQ), 12) == 0.36 and round(area(IM), 12) == -0.36
ALT = ("The complex plane with a square above the real axis and its mirror image below it. Arrows along the sides "
       "show that the corners of the upper square run counterclockwise and those of the lower square clockwise. The "
       "corners are numbered 1 to 4 in both squares.")


def xy(z):
    return (z.real, z.imag)


@figure("n5-hol-conjugate", size=(FULL * 0.35, 2.0), alt=ALT)
def conj(c):
    c.view(-0.25, 2.0, -1.35, 1.35)
    c.axes(-0.15, 1.9, -1.25, 1.25, xlabel="x", ylabel="y", xticks=[1], yticks=[])
    for ps, col, pos in ((SQ, "accent", "above"), (IM, "ink", "below")):
        c.region([xy(z) for z in ps], color=col, k=0.85, edge=col)
        for i in range(4):
            p, q = ps[i], ps[(i + 1) % 4]
            c.arrow(xy(p + 0.25 * (q - p)), xy(p + 0.75 * (q - p)), color=col, width=0.7)
            c.label(xy(p), str(i + 1), pos="left" if i in (0, 3) else "right", size="scriptsize", math=False)
