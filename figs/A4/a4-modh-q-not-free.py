"""A4, Chapter 8, fig:modh-q-not-free. The chain Z, (1/2)Z, (1/4)Z, (1/8)Z inside Q.

Row i draws the points of (1/2^i)Z in the interval [0, 2]. The points that were already in the row above are ink, and
the new points, halfway between two old ones, are accent. The program checks that each row contains the one above,
and that each row misses a point of the next.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

ROWS = [[Fr(k, 2 ** i) for k in range(2 * 2 ** i + 1)] for i in range(4)]
for i in range(1, 4):
    assert set(ROWS[i - 1]) < set(ROWS[i])
    assert len(set(ROWS[i]) - set(ROWS[i - 1])) == 2 * 2 ** (i - 1)
NAMES = [r"\mathbb{Z}", r"\tfrac12\mathbb{Z}", r"\tfrac14\mathbb{Z}", r"\tfrac18\mathbb{Z}"]

ALT = ("Four horizontal segments from 0 to 2, one under the other, labelled Z, one half Z, one quarter Z and one "
       "eighth Z. The top one has dots at 0, 1 and 2. Each lower one has the dots of the one above and a new dot, "
       "drawn in a second colour, halfway between each two of them, so the bottom one has 17 dots.")

W = 1.8          # the length in units of the interval from 0 to 2
H = 0.45


@figure("a4-modh-q-not-free", size=(4.0, 1.9), alt=ALT)
def q_not_free(c):
    for i, row in enumerate(ROWS):
        y = -i * H
        c.segment((0, y), (2 * W, y), color="muted", width=0.5)
        c.label((-0.1, y), NAMES[i], pos="left", size="footnotesize")
        old = set(ROWS[i - 1]) if i else set(row)
        for q in row:
            c.point((float(q) * W, y), color="ink" if q in old else "accent", r=1.9 if q in old else 1.6)
    for x in (0, 1, 2):
        c.label((x * W, -3 * H), str(x), pos="below", size="footnotesize", gap=4)
