"""A7, Chapter 2, fig:lclz-support. The supports of k[x, y]/(xy) and k[x, y]/(x^2, xy), drawn by their real points.

For M = A/I the support is V(I). Left: V(xy), the two axes. Right: V(x^2, xy) = V(x), the y-axis, with the origin
ringed, where the module has more than the line. The program checks the zero sets on a grid, and that the radical
of (x^2, xy) is (x): x^2 and xy vanish exactly where x does.
"""

from mhb.figlib import WIDE, figure, tint

GRID = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
LEFT = {(x, y) for x, y in GRID if x * y == 0}
RIGHT = {(x, y) for x, y in GRID if x * x == 0 and x * y == 0}
assert LEFT == {(x, y) for x, y in GRID if x == 0 or y == 0}
assert RIGHT == {(0, y) for y in range(-3, 4)}
assert RIGHT < LEFT

ALT = ("Two panels. Left: two crossing axes, labeled Supp k[x, y]/(xy) = V(xy). Right: the vertical axis only, "
       "labeled V(x^2, xy) = V(x), the support of k[x, y]/(x^2, xy), with a ring around the origin.")

COL = "accent"
R = 1.2


@figure("a7-lclz-support", size=(WIDE, 1.9), panels=2, alt=ALT)
def support(left, right):
    for c in (left, right):
        c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], color="muted", width=0.4)
        c.curve([(0, -R), (0, R)], color=COL)
    left.curve([(-R, 0), (R, 0)], color=COL)
    left.label((0, -R), "V(xy)", pos="below", size="footnotesize")
    right.circle((0, 0), 0.15, color=COL, width=0.7)
    right.point((0, 0), color=COL)
    right.label((0, -R), "V(x^2, xy) = V(x)", pos="below", size="footnotesize")
