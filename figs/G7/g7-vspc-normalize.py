"""G7, Chapter 12, fig:vspc-normalize. The normalizations of the node and of the cusp.

The node y^2 = x^2(x + 1) has the map t -> (t^2 - 1, t^3 - t), and the cusp y^2 = x^3 has t -> (t^2, t^3). The program checks
both maps, and that t = 1 and t = -1 go to the double point.
"""

from mhb.figlib import FULL, figure

node = lambda t: (t * t - 1, t ** 3 - t)
cusp = lambda t: (t * t, t ** 3)
for i in range(-15, 16):
    (x, y), (z, w) = node(i / 10), cusp(i / 10)
    assert abs(y * y - x * x * (x + 1)) < 1e-9 and abs(w * w - z ** 3) < 1e-9
assert node(1) == node(-1) == (0, 0)

ALT = ("Two pictures. In each one a horizontal line with the coordinate t is above, and an arrow nu goes down to a curve. On the "
       "left the points t = -1 and t = 1 go to the double point of a node. On the right the point t = 0 goes to the sharp "
       "point of a cusp.")
Y0 = 2.55


@figure("g7-vspc-normalize", size=(FULL * 0.92, 2.9), panels=2, alt=ALT)
def normalize(a, b):
    for c, f, T, S, shift, marks in ((a, node, 1.5, 0.75, 0.0, (-1, 1)), (b, cusp, 1.25, 0.72, -0.6, (0,))):
        c.segment((-1.7, Y0), (1.7, Y0), color="accent", width=1.0)
        c.label((1.7, Y0), r"\mathbb{A}^1", pos="right", size="footnotesize")
        put = lambda p: (p[0] + shift, S * p[1])
        c.curve([put(f(-T + 2 * T * i / 200)) for i in range(201)])
        for t in marks:
            c.point((t, Y0), f"t = {t}", pos="above", color="ink", size="footnotesize")
        c.point(put(f(marks[0])), color="ink")
        c.arrow((0, Y0 - 0.25), (0, Y0 - 0.95), color="ink", width=0.7)
        c.label((0, Y0 - 0.6), r"\nu", pos="right", size="footnotesize")
