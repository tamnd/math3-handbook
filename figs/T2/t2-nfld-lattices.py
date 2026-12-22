"""T2, Chapter 1, fig:nfld-lattices. The integers of Q(sqrt(-5)) and of Q(sqrt(-23)) in the complex plane.

For d = -5 = 3 mod 4 the basis is 1, sqrt(-5), and for d = -23 = 1 mod 4 it is 1, (1 + sqrt(-23))/2. The program checks
the traces and norms of the drawn points, and that every point r + s sqrt(d) near 0 with integral trace and norm and
r, s in (1/6)Z is one of them.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

XM, YM = 3.1, 5.0


def lattice(d):
    half = d % 4 == 1
    out = set()
    for b in range(-6, 7):
        for a in range(-9, 10):
            r, s = (F(2 * a + b, 2), F(b, 2)) if half else (F(a), F(b))
            assert (2 * r).denominator == 1 and (r * r - d * s * s).denominator == 1
            if abs(r) <= XM and abs(float(s)) * math.sqrt(-d) <= YM:
                out.add((r, s))
    return out


for D in (-5, -23):
    brute = {(F(i, 6), F(j, 6)) for i in range(-18, 19) for j in range(-14, 15)
             if (F(i, 3)).denominator == 1 and (F(i, 6) ** 2 - D * F(j, 6) ** 2).denominator == 1
             and abs(j / 6) * math.sqrt(-D) <= YM}
    assert brute == lattice(D)

ALT = ("Two panels of dots at one scale. Left, d = -5: the rows are 2.24 apart and stand exactly above each other, "
       "and the cell is a rectangle. Right, d = -23: the rows are 2.40 apart, each row is shifted by one half against "
       "the next, and the cell is a parallelogram.")


@figure("t2-nfld-lattices", size=(FULL, 3.1), panels=2, alt=ALT)
def plot(*cs):
    for c, d, name in zip(cs, (-5, -23), (r"\sqrt{-5}", r"\omega = (1 + \sqrt{-23})/2")):
        h = math.sqrt(-d)
        w = (0.5, h / 2) if d % 4 == 1 else (0.0, h)
        c.region([(0, 0), (1, 0), (1 + w[0], w[1]), w], color="accent")
        c.segment((-XM - 0.2, 0), (XM + 0.2, 0), color="muted", width=0.4)
        c.segment((0, -YM), (0, YM), color="muted", width=0.4)
        for r, s in sorted(lattice(d)):
            c.point((float(r), float(s) * h), color="accent", r=1.7)
        c.label((0, 0), "0", pos="below left", size="footnotesize")
        c.label((1, 0), "1", pos="below", size="footnotesize")
        c.label(w, name, pos="above right", size="footnotesize")
        c.caption = rf"$\mathbb{{Q}}(\sqrt{{{d}}})$"
