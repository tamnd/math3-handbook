"""D5, Chapter 5, fig:ffc-cosets. The cyclotomic cosets of 2 modulo 15 and modulo 23 as closed paths on a circle.

The residues lie clockwise from 0 at the top. Each path joins i to 2i. The program finds the cosets and checks their sizes,
1, 4, 4, 2, 4 modulo 15 and 1, 11, 11 modulo 23.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def cosets(n):
    seen, out = set(), []
    for s in range(n):
        k, i = [], s
        while i not in seen:
            seen.add(i)
            k.append(i)
            i = 2 * i % n
        if k:
            out.append(k)
    return out


K15, K23 = cosets(15), cosets(23)
assert K15 == [[0], [1, 2, 4, 8], [3, 6, 12, 9], [5, 10], [7, 14, 13, 11]]
assert K23[1] == [1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12] and [len(k) for k in K23] == [1, 11, 11]

ALT = ("Two circles of residues, clockwise from 0 at the top. On the left, modulo 15, are a quadrilateral through 1, 2, 4, "
       "8, a second one through 3, 6, 12, 9, a third one through 7, 14, 13, 11, a chord from 5 to 10 and the single point "
       "0. On the right, modulo 23, are two closed paths with 11 points each, one through 1, 2, 3, 4, 6, 8, 9, 12, 13, 16, "
       "18 and one through the other residues, and the single point 0.")


@figure("d5-ffc-cosets", size=(FULL, 2.75), alt=ALT)
def draw(c):
    for n, ks, cx in ((15, K15, 0.0), (23, K23, 3.0)):
        cols = ["muted", "series1", "series2", "series3", "series4"]

        def at(i, r=1.0):
            t = pi / 2 - 2 * pi * i / n
            return cx + r * cos(t), r * sin(t)

        c.circle((cx, 0), 1, color="light", width=0.5)
        for k, col in zip(ks, cols):
            if len(k) == 2:
                c.segment(at(k[0]), at(k[1]), color=col, width=1.1)
            elif len(k) > 2:
                c.polygon([at(i) for i in k], color=col, width=1.1)
            for i in k:
                c.point(at(i), color=col, r=2.2)
                c.label(at(i, 1.14), str(i), pos="center", size="scriptsize", gap=0)
