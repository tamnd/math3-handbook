"""N3, Chapter 3, fig:cmpl-extension.

The map q -> 2^q, defined on the rational numbers q of [0, 1], and its extension to [0, 1]. The dots are the values at
the rationals with denominator at most 12. They lie on one curve, the graph of the extension, drawn thin.

The method: the program computes 2^q for q = a/b as the b-th root of 2^a and checks the bound
|2^q - 2^p| <= 2 (2^(1/n) - 1) < 2/n for rationals with |q - p| <= 1/n that the text uses.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

Q = sorted({Fraction(a, b) for b in range(1, 13) for a in range(b + 1)})
VAL = {q: (2 ** q.numerator) ** (1 / q.denominator) for q in Q}
for n in (2, 3, 5, 8):
    for p in Q:
        for q in Q:
            if abs(q - p) <= Fraction(1, n):
                assert abs(VAL[q] - VAL[p]) <= 2 * (2 ** (1 / n) - 1) + 1e-12 < 2 / n
ALT = ("Axes with x from 0 to 1 and y from 1 to 2. Many dots, at the points (q, 2^q) for fractions q with small "
       "denominators, lie along a rising curve from (0, 1) to (1, 2). The curve itself, the graph of 2^x, is drawn "
       "thin through the dots and fills the gaps between them.")


@figure("n3-cmpl-extension", size=(FULL, 2.0), alt=ALT)
def ext(c):
    c.view(-0.12, 1.2, 0.72, 2.2)
    c.axes(0, 1.05, 0.85, 2.05, xticks=(0.5, 1), yticks=(1, 1.5, 2), origin=(0, 0.85), zero="", over=0.06)
    c.curve([(t / 400, 2 ** (t / 400)) for t in range(401)], color="accent", width=0.6)
    for q in Q:
        c.point((float(q), VAL[q]), color="ink", r=1.0 if q.denominator > 4 else 1.4)
    c.label((0.62, 2 ** 0.62), "2^x", pos="above left", size="footnotesize", color="accent")
