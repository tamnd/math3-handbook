"""T4, Chapter 6, fig:ecff-opening.

The 104 affine points of y^2 = x^3 + x + 1 over F_101, as dots in the square grid 0 <= x, y <= 100. The dashed line
y = 50.5 is the axis of symmetry: (x, y) and (x, 101 - y) lie on the curve together. The point (0, 1) is marked.

The method: the program lists the pairs (x, y) of residues modulo 101 with y^2 = x^3 + x + 1, checks that there are
104 of them, that the set is closed under y -> 101 - y, and that (0, 1) is one of them.
"""

from mhb.figlib import FULL, figure

PR = 101
PTS = [(x, y) for x in range(PR) for y in range(PR) if (y * y - x ** 3 - x - 1) % PR == 0]
assert len(PTS) == 104
assert all((x, (PR - y) % PR) in PTS for x, y in PTS)
assert all(y != 0 for _, y in PTS)
assert (0, 1) in PTS

ALT = ("A square plot with x and y from 0 to 100 and 104 scattered dots, with no visible pattern except a mirror "
       "symmetry about a dashed horizontal line at y = 50.5. The dot at (0, 1), in the bottom left corner, is marked "
       "and labelled.")


@figure("t4-ecff-opening", size=(FULL * 0.8, 3.4), alt=ALT)
def opening(c):
    c.view(-24, 112, -12, 112)
    c.axes(0, 103, 0, 103, xlabel="x", ylabel="y", xticks=[0, 50, 100], yticks=[50, 100], over=4)
    c.segment((0, 50.5), (102, 50.5), color="muted", width=0.5, dash="dashed")
    for p in PTS:
        if p != (0, 1):
            c.point(p, r=1.3)
    c.point((0, 1), r=2.2, color="accent")
    c.label((0, 1), "(0, 1)", pos="left", color="accent", gap=3)
