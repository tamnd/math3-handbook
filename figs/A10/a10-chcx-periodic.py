"""A10, Chapter 1, fig:chcx-periodic. The complex Z/4 with all maps 2, and its image under - x Z/2.

Top row: four copies of the elements 0, 1, 2, 3 of Z/4, with a segment from each n to 2n mod 4 in the next copy. The
elements 0 and 2 are the kernel and the image. Bottom row: four copies of Z/2, where multiplication by 2 is 0. The
coloured dots are the cocycles that are not coboundaries. The program computes kernels and images.
"""

from mhb.figlib import FULL, figure


def data(m):
    ker = {n for n in range(m) if 2 * n % m == 0}
    im = {2 * n % m for n in range(m)}
    return ker, im


assert data(4) == ({0, 2}, {0, 2})
assert data(2) == ({0, 1}, {0})

ALT = ("Two rows of four columns of dots. In the upper row each column has the elements 0, 1, 2 and 3 of Z/4, and "
       "lines go from 1 and 3 to 2 and from 0 and 2 to 0 in the next column. In the lower row each column has the "
       "elements 0 and 1 of Z/2, and all lines go to 0. The dots of 1 in the lower row are coloured.")

DX, DY = 1.5, 0.3


@figure("a10-chcx-periodic", size=(FULL, 2.8), alt=ALT)
def periodic(c):
    for m, y0, name in ((4, 1.3, r"\mathbb{Z}/4"), (2, 0.0, r"\mathbb{Z}/2")):
        ker, im = data(m)
        for k in range(4):
            for n in range(m):
                if k < 3:
                    c.arrow((k * DX + 0.08, y0 + n * DY), ((k + 1) * DX - 0.1, y0 + (2 * n % m) * DY),
                            color="ink" if n in ker else "muted", width=0.5)
                c.point((k * DX, y0 + n * DY), str(n), pos="above", r=2.3, size="scriptsize",
                        color="accent" if n in ker - im else "ink")
        c.label((-0.75, y0 + (m - 1) * DY / 2), name, pos="center")
        for x in (-0.35, 3 * DX + 0.35):
            c.label((x, y0 + (m - 1) * DY / 2), r"\cdots", pos="center", color="muted")
