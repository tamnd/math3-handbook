"""S9, Chapter 10, fig:scl-volume. A cube of side 1 and its copy with the scale factor 2: 2 layers of 4, 8 small
cubes."""

from mhb.figlib import FULL, figure
from s9kit_scl import cube


@figure("s9-scl-volume", size=(FULL, 1.9), alt="A small cube of side 1, and a large cube of side 2 drawn as 8 small cubes in 2 layers of 4.")
def volume(c):
    assert 2 * 2 * 2 == 8
    cube(c, (0, 0), 1.0, 1)
    c.label((0.5, 0), "1", pos="below", size="small", gap=3)
    c.text((2.5, 0.9), "$\\times 2$", pos="center", size="small", color="accent")
    cube(c, (4, 0), 2.0, 2)
    c.label((5, 0), "2", pos="below", size="small", gap=3)
    c.label((4, 1), "2", pos="left", size="small", gap=3)
    c.text((7.4, 1.2), "$2 \\times 2 \\times 2 = 8$ small cubes", pos="right", size="small")
