"""P5, Chapter 9, fig:ccth-codebook. A random table of 8 codewords and a received word.

The bits of the table and the flips of the noise 0.1 come from numpy.random.default_rng(5). The program checks that the
sent word 5 is the only closest one.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

rng = np.random.default_rng(5)
CODE = rng.integers(0, 2, size=(8, 20))
SENT = 5
OUT = CODE[SENT - 1] ^ (rng.random(20) < 0.1)
AWAY = (CODE != OUT).sum(axis=1)
assert AWAY.argmin() == SENT - 1 and (AWAY == AWAY.min()).sum() == 1 and AWAY.min() == 2

ALT = ("A table of 8 rows and 20 columns with bits. A shaded cell is a one and a white cell is a zero. Row 5 has a thick "
       "frame. Below the table stands the received word, which differs from row 5 at two places. The numbers of "
       "different places on the right are LIST for the rows 1 to 8.")
ALT = ALT.replace("LIST", ", ".join(map(str, AWAY[:-1])) + " and " + str(AWAY[-1]))


@figure("p5-ccth-codebook", size=(FULL, 2.6), alt=ALT)
def codebook(c):
    def row(bits, y):
        for i, b in enumerate(bits):
            c.polygon([(i, y), (i + 1, y), (i + 1, y + 1), (i, y + 1)], fill=tint("accent", 0.45) if b else "white",
                      color="muted", width=0.4)

    for m, (bits, d) in enumerate(zip(CODE, AWAY), start=1):
        row(bits, 8 - m)
        c.label((-0.3, 8.5 - m), str(m), pos="left", size="footnotesize", gap=3)
        c.label((20.3, 8.5 - m), str(d), pos="right", size="footnotesize", gap=3,
                color="accent" if m == SENT else "ink")
    c.polygon([(0, 8 - SENT), (20, 8 - SENT), (20, 9 - SENT), (0, 9 - SENT)], color="ink", width=1.5)
    row(OUT, -1.8)
    c.label((-0.3, -1.3), "y", pos="left", size="footnotesize", gap=3)
    c.label((-0.3, 8.6), "m", pos="left", size="footnotesize", gap=3)
    c.text((20.3, 8.6), "distance", pos="right", size="footnotesize", gap=3)
