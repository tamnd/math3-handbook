"""A8, Chapter 2, fig:msk-converse. The element N = 1 + g of F_2[C_2] acting on the four vectors of F_2[C_2].

A vector a + bg is the pair (a, b). The program checks that N(a + bg) = (a + b)(1 + g), so that N sends 1 and g to
1 + g, and 1 + g and 0 to 0; that N^2 = 0; and that the image and the kernel of N are both the line {0, 1 + g}.
"""

from itertools import product

from mhb.figlib import FULL, figure


def times_n(v):
    a, b = v
    return ((a + b) % 2, (a + b) % 2)


PTS = list(product((0, 1), repeat=2))
assert times_n((1, 0)) == (1, 1) and times_n((0, 1)) == (1, 1)
assert times_n((1, 1)) == (0, 0) and times_n((0, 0)) == (0, 0)
assert all(times_n(times_n(v)) == (0, 0) for v in PTS)
IMAGE = {times_n(v) for v in PTS}
KERNEL = {v for v in PTS if times_n(v) == (0, 0)}
assert IMAGE == KERNEL == {(0, 0), (1, 1)}

NAMES = {(0, 0): "0", (1, 0): "1", (0, 1): "g", (1, 1): "1 + g"}
ALT = ("The four vectors 0, 1, g and 1 + g of F 2 C 2 at the corners of a square. Arrows labeled N go from 1 and from g "
       "to 1 + g, and from 1 + g to 0. The line through 0 and 1 + g is shaded as both the image and the kernel of N. "
       "On the right: N = 1 + g and N squared = 2N = 0.")


@figure("a8-msk-converse", size=(FULL, 1.7), alt=ALT)
def converse(c):
    s = 2.0
    P = {v: (v[0] * s, v[1] * s) for v in PTS}
    c.segment(P[(0, 0)], P[(1, 1)], color="series2", width=2.4)
    c.arrow((s, 0.15), (s, s - 0.2), color="series1", width=0.9, label="N", pos="right", at=0.5)
    c.arrow((0.15, s), (s - 0.2, s), color="series1", width=0.9, label="N", pos="above", at=0.5)
    c.path([(s - 0.15, s - 0.25), (s * 0.55, s * 0.2), (0.2, 0.05)], color="series1", width=0.9, arrow="->",
           smooth=True)
    c.label((s * 0.62, s * 0.08), "N", pos="below", color="series1", size="footnotesize")
    where = {(0, 0): "below left", (1, 0): "below right", (0, 1): "above left", (1, 1): "above right"}
    for v in PTS:
        c.point(P[v], NAMES[v], pos=where[v], size="footnotesize")
    c.text((-1.4, s / 2), "image = kernel", color="series2", size="footnotesize")
    c.label((6.8, 1.5), r"N = 1 + g", pos="center", size="footnotesize")
    c.label((6.8, 0.8), r"N^2 = 1 + 2g + g^2 = 2N = 0", pos="center", size="footnotesize")
