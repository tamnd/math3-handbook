"""S2, Chapter 9, fig:len-cubes. (a) A pencil lies on a row of 9 small cubes of the base ten blocks, end to end, so it is 9 centimetres long; (b) a rod of the blocks lies down: its ten squares make 10 centimetres.

Method: cube() of the kit for the squares, side 1 (one centimetre of the picture); pencil() of s2len on top of the row. The code checks the counts 9 and 10.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, cube
from s2len import pencil

N = 9


ALT = ("(a) A pencil lies on top of a row of 9 small cubes and is exactly as long as the row; the label says 9 "
       "cubes: 9 cm. (b) A rod of 10 squares lying down, with a brace under it marked 10 cm.")


@figure("s2-len-cubes", size=(FULL, 1.25), panels=2, ratios=(1.0, 1.0), alt=ALT)
def cubes(a, b):
    kid(a)
    kid(b)
    check("cubes", N, 9)
    for k in range(N):
        cube(a, k, 0, 1.0)
    pencil(a, 0, N, 1.1, h=0.7)
    a.path([(-0.2, -0.4), (10.4, 2.0)], color=None)
    a.caption = "9 cubes: 9 cm"
    for k in range(10):
        cube(b, k, 0, 1.0)
    check("rod", 10, 10)
    b.brace((10, -0.15), (0, -0.15), "10 cm", math=False)
    b.path([(-0.2, -1.6), (10.4, 2.0)], color=None)
    b.caption = "a rod: 10 cm"
