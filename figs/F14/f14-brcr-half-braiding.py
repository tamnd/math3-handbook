"""F14, Chapter 5, fig:brcr-half-braiding. The rule for a half braiding.

The program checks that on the right the strand Z lies in front at both crossings and ends on the right.
"""

from mhb.figlib import FULL, figure

from _braids14 import behind, braid, run
from _strings14 import down, strand

rows, pairs = run([2, 1], 3)
assert pairs == [(1, 2), (1, 3)] and rows[-1] == [2, 3, 1]
THICK, THIN = 2.4, 1.2

ALT = ("An equation between two pictures, read from top to bottom. The strand Z is thick. Left: Z crosses in one step in "
       "front of two parallel thin strands X and Y that are close together. Right: Z first crosses in front of X and then "
       "in front of Y. In both pictures the order is Z, X, Y above and X, Y, Z below.")


@figure("f14-brcr-half-braiding", size=(FULL, 2.0), alt=ALT)
def half_braiding(a):
    top, low = 0.0, -2.4
    line = [(0, top), *down([(0, top - 0.2), (1.9, low + 0.2)], 80), (1.9, low)]
    for u, v in ((1.6, 0.0), (1.9, 0.3)):
        behind(a, [(u, top), *down([(u, top - 0.2), (v, low + 0.2)], 120), (v, low)], line, 0.16, width=THIN)
    strand(a, line, color="accent", width=THICK)
    for y in (top + 0.2, low - 0.22):
        a.label((0 if y > 0 else 1.9, y), "Z", pos="center", size="small")
        a.label((1.75 if y > 0 else 0.15, y), r"X \otimes Y", pos="center", size="small")
    a.label((2.95, -1.2), "=", pos="center")
    end = braid(a, [2, 1], 3, x0=4.0, dx=1.0, dy=1.0, gap=0.16, colors=("accent", "ink", "ink"),
                widths=(THICK, THIN, THIN), above=("Z", "X", "Y"), below=("X", "Y", "Z"))
    assert abs(end - low) < 1e-9
    a.label((0.95, low - 0.72), r"\gamma_{X \otimes Y}", pos="center", size="small")
    a.label((5.0, low - 0.72), r"(1_X \otimes \gamma_Y) \circ (\gamma_X \otimes 1_Y)", pos="center", size="small")
