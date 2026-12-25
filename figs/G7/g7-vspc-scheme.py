"""G7, Chapter 12, fig:vspc-scheme. The map x -> x^2 = a, its fibres over a = 1 and a = 0, and the fibre over 0 twice.

The parabola is drawn with the axis a to the right. The program checks the points of the fibres.
"""

from mhb.figlib import FULL, figure

X = 1.35
fibre = lambda a: [x for x in (-1.0, 0.0, 1.0) if x * x == a]
assert fibre(1) == [-1.0, 1.0] and fibre(0) == [0.0]
BASE = -2.1

ALT = ("On the left a parabola that opens to the right, over a horizontal line with the coordinate a. Over a = 1 there are two "
       "marked points, and over a = 0 there is one, the vertex. On the right the fibre over 0 is drawn twice: for a variety "
       "it is a point with the ring k, and for a scheme it is a point with a small vertical arrow and the ring k[x]/(x^2).")


@figure("g7-vspc-scheme", size=(FULL, 2.5), panels=2, alt=ALT)
def scheme(a, b):
    a.curve([(x * x, x) for x in (-X + 2 * X * i / 120 for i in range(121))])
    a.arrow((-0.6, BASE), (2.3, BASE), color="ink", width=0.7)
    a.label((2.3, BASE), "a", pos="right", size="footnotesize")
    a.arrow((-0.6, -X), (-0.6, X + 0.1), color="muted", width=0.5)
    a.label((-0.6, X + 0.1), "x", pos="above", size="footnotesize")
    for z, name in ((0, "0"), (1, "1")):
        a.segment((z, BASE), (z, max(fibre(z))), color="muted", width=0.5, dash="dashed")
        a.point((z, BASE), name, pos="below", color="ink", size="footnotesize")
        for x in fibre(z):
            a.point((z, x), color="ink")
    a.label((1.5, 1.25), "a = x^2", pos="below right", size="footnotesize", gap=4)
    for y, word, ring in ((0.7, "variety", "k"), (-0.9, "scheme", "k[x]/(x^2)")):
        b.text((-1.9, y), word, pos="right", size="small")
        b.point((0, y), color="ink")
        b.label((0.5, y), ring, pos="right", size="small")
    b.arrow((0, -0.9), (0, -0.35), color="accent", width=1.2)
    b.label((0, -0.35), "x", pos="above", color="accent", size="footnotesize")
