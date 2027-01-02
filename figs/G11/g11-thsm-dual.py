"""G11, Chapter 3, fig:thsm-dual. The dual class of a closed curve on the torus.

The torus M is the square [0, 2] x [0, 2] with the opposite sides glued; single arrows mark the glued vertical sides and double
arrows the glued horizontal sides. The curve Z is the vertical line x = 1, a closed curve on M. Its tube U = e(nu) is the band
|x - 1| < 1/4, and the normal segments are horizontal. In (b) the curve C is the horizontal line y = 1, also closed on M. It
meets Z once, at (1, 1), and crosses it there. The program checks that C meets Z in one point and that the point lies in the
tube, and that the tube does not reach the glued sides.
"""

from mhb.figlib import FULL, figure

S = 2.0
ZX, CY, HW = 1.0, 1.0, 0.25
NORMALS = [0.2, 0.55, 0.9, 1.25, 1.6, 1.85]
assert 0 < ZX - HW and ZX + HW < S
assert all(0 < y < S for y in NORMALS)
assert 0 < CY < S and ZX - HW < ZX < ZX + HW                  # C meets Z once, at (ZX, CY), inside the tube

ALT = ("Two panels, each a square with arrows on its sides that show how the sides are glued to a torus. On the left, a "
       "vertical line Z through the middle of the square, a closed curve on the torus, and a band U around it with short "
       "horizontal segments, the normal segments of the tube. On the right, the same line Z and a horizontal line C through "
       "the middle. They cross in one point, marked plus one.")


def torus(a):
    a.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.8)
    for x in (0, S):
        a.arrow((x, 0.2 * S), (x, 0.3 * S), color="ink", width=0.8)
    for y in (0, S):
        a.arrow((0.16 * S, y), (0.24 * S, y), color="ink", width=0.8)
        a.arrow((0.25 * S, y), (0.33 * S, y), color="ink", width=0.8)
    a.label((0, 0), "M", pos="below left", gap=3)


@figure("g11-thsm-dual", size=(FULL, 2.3), panels=2, alt=ALT)
def dual(a, b):
    torus(a)
    a.region([(ZX - HW, 0), (ZX + HW, 0), (ZX + HW, S), (ZX - HW, S)], color="series1", k=0.82)
    for y in NORMALS:
        a.segment((ZX - HW, y), (ZX + HW, y), color="series1", width=0.5)
    a.segment((ZX, 0), (ZX, S), color="series2", width=1.4)
    a.label((ZX, 0.35 * S), "Z", pos="left", color="series2", gap=8)
    a.label((ZX + HW, 0.82 * S), "U", pos="right", color="series1", gap=3)
    torus(b)
    b.segment((ZX, 0), (ZX, S), color="series2", width=1.4)
    b.segment((0, CY), (S, CY), color="series3", width=1.4)
    b.point((ZX, CY), "+1", pos="above right", gap=3)
    b.label((ZX, 0.2 * S), "Z", pos="right", color="series2", gap=3)
    b.label((0.75 * S, CY), "C", pos="above", color="series3", gap=3)
