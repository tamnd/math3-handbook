"""D2, Chapter 10, fig:pol-bracelets. Two words in different necklaces but in one bracelet.

The method: the program checks that no turn of the 6 places takes 001011 to 001101, and that the reflection
i -> 1 - i mod 6 does. It draws 001011 on the left circle, clockwise from the marked bead, and its mirror image in
the vertical dashed line on the right circle. It checks that the right circle, read clockwise from its marked bead,
gives 001101.
"""

import math

from mhb.figlib import WIDE, figure, style

A, B = "001011", "001101"
N = 6
assert all(A[-r:] + A[:-r] != B for r in range(N))
assert "".join(A[(1 - i) % N] for i in range(N)) == B

# left bead i sits at the angle 90 - 60 i; the mirror in a vertical line sends the angle t to 180 - t
LEFT = {90 - 60 * i: A[i] for i in range(N)}
RIGHT = {(180 - t) % 360: b for t, b in LEFT.items()}
START = 150
READ = "".join(RIGHT[(START - 60 * j) % 360] for j in range(N))
assert READ == B

ALT = ("Two circles of six beads, black for 1 and white for 0, with a vertical dashed line between them. The left "
       "circle reads 001011 clockwise from its marked bead at the top. The right circle is its mirror image in the "
       "dashed line and reads 001101 clockwise from its marked bead at the upper left. The words are written under "
       "the circles.")


def necklace(c, x, beads, start, word, col):
    c.circle((x, 0), 0.6, color=col, width=style.VECTOR)
    for t, b in beads.items():
        a = math.radians(t)
        p = (x + 0.6 * math.cos(a), 0.6 * math.sin(a))
        c.circle(p, 0.13, color="ink", width=style.VECTOR, fill="ink" if b == "1" else "white")
    a = math.radians(start)
    c.segment((x + 0.8 * math.cos(a), 0.8 * math.sin(a)), (x + 0.95 * math.cos(a), 0.95 * math.sin(a)),
              color=col, width=style.VECTOR)
    c.text((x, -1.05), word, size="footnotesize", color=col)


@figure("d2-pol-bracelets", size=(WIDE, 1.55), alt=ALT)
def bracelets(c):
    necklace(c, 0, LEFT, 90, A, "series1")
    necklace(c, 2.2, RIGHT, START, B, "series2")
    c.segment((1.1, -1.0), (1.1, 1.0), color="muted", width=style.VECTOR, dash="dashed")
