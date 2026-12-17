"""N6, Chapter 3, fig:omeas-dilation. A set of the plane and its image under x -> 2x.

The set E is the union of three unit squares [0, 1] x [0, 1], [1, 2] x [0, 1] and [0, 1] x [1, 2], an L of area 3.
Its image 2E under the dilation by 2 is the L of the squares of side 2 at (0, 0), (2, 0) and (0, 2). Each unit
square of E becomes a square of side 2, which is four unit squares, so 2E has the area 12 = 2^2 * 3. In R^n the
same count gives m(rE) = |r|^n m(E). The program checks that the image of each square of E is the union of four
unit squares of 2E, and counts 12 of them.
"""

from mhb.figlib import FULL, figure

E = [(0, 0), (1, 0), (0, 1)]
TWO_E = sorted({(2 * i + a, 2 * j + b) for i, j in E for a in (0, 1) for b in (0, 1)})
assert len(TWO_E) == 12 and len(TWO_E) == 2 ** 2 * len(E)

ALT = ("Two panels on one grid. Left: an L-shaped set E made of three unit squares. Right: the set 2E, an L twice "
       "as wide and twice as high, made of twelve unit squares; one of its squares of side 2 is outlined to show "
       "that it is four unit squares.")


@figure("n6-omeas-dilation", size=(FULL * 0.8, 1.8), panels=2, alt=ALT)
def dilation(a, b):
    for p, cells, top in ((a, E, 2), (b, TWO_E, 4)):
        p.grid(0, 4.4, 0, 4.4, 1.0)
        for i, j in cells:
            p.region([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], color="accent", k=0.55, edge="white",
                     width=0.4)
        p.point((0, 0), color="ink", r=1.4)
    b.polygon([(2, 0), (4, 0), (4, 2), (2, 2)], color="ink", width=1.0)
    a.polygon([(1, 0), (2, 0), (2, 1), (1, 1)], color="ink", width=1.0)
    a.caption = r"$E$, area $3$"
    b.caption = r"$2E$, area $12$"
