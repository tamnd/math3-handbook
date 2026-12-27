"""F14, Chapter 5, fig:brcr-hexagon. The first hexagon as an equation between two pictures.

The program checks that on the right the strand A lies in front at both crossings and ends on the right.
"""

from mhb.figlib import FULL, figure

from _braids14 import behind, braid, run
from _strings14 import down, strand

rows, pairs = run([2, 1], 3)
assert pairs == [(1, 2), (1, 3)] and rows[-1] == [2, 3, 1]

ALT = ("An equation between two pictures, read from top to bottom. Left: two parallel strands B and C, close together, go "
       "from the upper right to the lower left, and the strand A crosses in front of both in one step. Right: the strand A "
       "first crosses in front of B and then in front of C. In both pictures the order is A, B, C above and B, C, A below.")


@figure("f14-brcr-hexagon", size=(FULL, 2.0), alt=ALT)
def hexagon(a):
    top, low = 0.0, -2.4
    line = down([(0, top - 0.2), (1.9, low + 0.2)], 80)
    line = [(0, top), *line, (1.9, low)]
    for u, v, name in ((1.6, 0.0, "B"), (1.9, 0.3, "C")):
        behind(a, [(u, top), *down([(u, top - 0.2), (v, low + 0.2)], 120), (v, low)], line, 0.14)
    strand(a, line, color="accent")
    for y in (top + 0.2, low - 0.22):
        a.label((0 if y > 0 else 1.9, y), "A", pos="center", size="small")
        a.label((1.75 if y > 0 else 0.15, y), r"B \otimes C", pos="center", size="small")
    a.label((2.95, -1.2), "=", pos="center")
    end = braid(a, [2, 1], 3, x0=4.0, dx=1.0, dy=1.0, colors=("accent", "ink", "ink"), above=("A", "B", "C"),
                below=("B", "C", "A"))
    assert abs(end - low) < 1e-9
    a.label((0.95, low - 0.72), r"\sigma_{A, B \otimes C}", pos="center", size="small")
    a.label((5.0, low - 0.72), r"(1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C)", pos="center", size="small")
