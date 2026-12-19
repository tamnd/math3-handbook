"""A5, Chapter 4, fig:sepn-primitive. The values a + c b for the conjugates a = +-sqrt 2 and b = +-sqrt 3.

The four lines y = a + c b in the (c, y) plane come in two parallel pairs. Two lines meet at c = 0 (twice, at
y = +-sqrt 2) and at c = +-sqrt(2/3) = +-0.816 (at y = 0). For every other c the four values are distinct, so
sqrt 2 + c sqrt 3 has four distinct conjugates; at c = 1 they are +-sqrt 2 +- sqrt 3. The graph is drawn at 0.3 of its
height. The program finds all crossings and checks them.
"""

import itertools
import math

from mhb.figlib import figure

S2, S3 = math.sqrt(2), math.sqrt(3)
LINES = [(S2, S3), (-S2, S3), (S2, -S3), (-S2, -S3)]
CROSS = []
for (a1, b1), (a2, b2) in itertools.combinations(LINES, 2):
    if b1 != b2:
        c = (a2 - a1) / (b1 - b2)
        CROSS.append((round(c, 9), round(a1 + c * b1, 9)))
CROSS.sort()
C0 = math.sqrt(2 / 3)
assert len(CROSS) == 4
assert all(abs(x - y) < 1e-9 for p, q in zip(CROSS, [(-C0, 0), (0, -S2), (0, S2), (C0, 0)]) for x, y in zip(p, q))
VALUES = sorted(a + b for a, b in LINES)
assert len(set(round(v, 9) for v in VALUES)) == 4 and abs(VALUES[-1] - (S2 + S3)) < 1e-12

ALT = ("Four straight lines over c from minus 1.6 to 1.6, the values plus or minus root 2 plus c times plus or minus "
       "root 3. The two lines with slope root 3 are parallel, and so are the two with slope minus root 3. Crossings "
       "are marked at c equal to 0, at height plus and minus root 2, and at c equal to plus and minus 0.816 on the "
       "c axis. A dashed vertical line at c equal to 1 meets the four lines at four distinct points.")

NAMES = [r"\sqrt{2} + c\sqrt{3}", r"-\sqrt{2} + c\sqrt{3}", r"\sqrt{2} - c\sqrt{3}", r"-\sqrt{2} - c\sqrt{3}"]
H = 0.3  # vertical scale


@figure("a5-sepn-primitive", size=(5.3, 2.7), alt=ALT)
def lines(c):
    c.axes(-1.6, 1.6, -1.35, 1.35, xlabel="c", ylabel="", xticks=(), yticks=(), zero="", over=0.25)
    c.helper((1, -1.3), (1, 1.3))
    c.label((1, 1.3), "c = 1", pos="above", size="footnotesize")
    for (a, b), nm in zip(LINES, NAMES):
        c.curve([(-1.6, (a - 1.6 * b) * H), (1.6, (a + 1.6 * b) * H)], width=0.9)
        c.label((1.6, (a + 1.6 * b) * H), nm, pos="right", size="footnotesize")
    for x, y in CROSS:
        c.point((x, y * H), color="ink", r=2.2)
    c.label((-C0, 0), "-0.816", pos="below", size="footnotesize", gap=6)
    c.label((C0 - 0.06, 0), "0.816", pos="below", size="footnotesize", gap=6)
    c.label((0, S2 * H), r"\sqrt{2}", pos=64, size="footnotesize", gap=18)
    c.label((0, -S2 * H), r"-\sqrt{2}", pos=-64, size="footnotesize", gap=18)
    for v in VALUES:
        c.point((1, v * H), color="accent", r=2.0, hollow=True)
