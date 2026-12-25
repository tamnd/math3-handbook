"""T2, Chapter 2, fig:nrmd-roots. The roots of x^3 - x - 1 and the lengths of their differences.

The program checks the printed roots and lengths, that the product of the lengths is sqrt 23, and that the product of
the squares of the differences is -23.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B, C = sorted(np.roots([1, 0, -1, -1]), key=lambda z: (-z.real, -z.imag))
assert abs(A.imag) < 1e-12 and round(A.real, 4) == 1.3247
assert round(B.real, 4) == -0.6624 and round(B.imag, 4) == 0.5623 and abs(B - C.conjugate()) < 1e-9
L = [abs(A - B), abs(A - C), abs(B - C)]
assert [f"{t:.4f}" for t in L] == ["2.0651", "2.0651", "1.1246"]
assert math.isclose(math.prod(L), math.sqrt(23)) and round(math.sqrt(23), 3) == 4.796
assert abs(((A - B) * (A - C) * (B - C)) ** 2 + 23) < 1e-9

ALT = ("The complex plane with a triangle of three points: 1.3247 on the real axis and the two conjugate points "
       "-0.6624 + 0.5623i and -0.6624 - 0.5623i. The long sides are marked 2.0651, the short vertical side 1.1246.")


@figure("t2-nrmd-roots", size=(3.3, 2.1), alt=ALT)
def plot(c):
    c.view(-1.55, 2.0, -0.95, 0.95)
    a, b, d = ((z.real, z.imag) for z in (A, B, C))
    c.axes(-1.45, 1.85, -0.9, 0.9, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1],
           yticks=[], over=0.05)
    for p, q in ((a, b), (a, d), (b, d)):
        c.segment(p, q, color="accent", width=1.1)
    for p in (a, b, d):
        c.point(p, color="accent", r=2.0)
    c.label(a, "1.3247", pos="above right", size="scriptsize")
    c.label(b, "-0.6624 + 0.5623i", pos="above", size="scriptsize")
    c.label(d, "-0.6624 - 0.5623i", pos="below", size="scriptsize")
    c.label(((a[0] + b[0]) / 2, b[1] / 2), "2.0651", pos="above right", size="scriptsize", color="accent")
    c.label(((a[0] + d[0]) / 2, d[1] / 2), "2.0651", pos="below right", size="scriptsize", color="accent")
    c.label((b[0], 0.2), "1.1246", pos="left", size="scriptsize", color="accent")
