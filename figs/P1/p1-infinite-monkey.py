"""P1, Chapter 2, fig:cp-infinite-monkey. A random text cut into blocks of four letters, one of which spells MATH.

The text has 80 letters from a fixed seed, with each of the 26 letters equally likely, except that block 13 is set
to MATH so that the figure shows a success. The blocks are separated by thick lines and labelled A_1 to A_20; the
block that spells MATH is in the accent colour. The program checks that no other block spells MATH, and it
computes the chance 26^-4 of one block.
"""

import string

import numpy as np

from mhb.figlib import FULL, figure, style, tint

rng = np.random.default_rng(1913)
LETTERS = [string.ascii_uppercase[k] for k in rng.integers(0, 26, 80)]
HIT = 12
H = 1.4
LETTERS[4 * HIT:4 * HIT + 4] = list("MATH")
BLOCKS = ["".join(LETTERS[4 * k:4 * k + 4]) for k in range(20)]
assert [k for k, b in enumerate(BLOCKS) if b == "MATH"] == [HIT]
assert 26 ** 4 == 456976

ALT = ("Two rows of 40 letters each, cut by thick lines into blocks of four. Under each block a label A 1 to A 20. "
       "The thirteenth block, which spells MATH, is shaded.")


def BOX(x0, y0, e=0.06):
    """The outline of a block of four letters, a little wider than the four cells."""
    return [(x0 - e, y0), (x0 + 4 + e, y0), (x0 + 4 + e, y0 + H), (x0 - e, y0 + H)]


@figure("p1-infinite-monkey", size=(FULL, 1.55), alt=ALT)
def monkey(c):
    for k, word in enumerate(BLOCKS):
        row, col = divmod(k, 10)
        x0, y0 = 4.3 * col, -3.0 * row
        if k == HIT:
            c.polygon(BOX(x0, y0), fill=tint("accent", 0.7),
                      color=None)
        for i, ch in enumerate(word):
            c.text((x0 + i + 0.5, y0 + H / 2), ch, size="scriptsize")
            if i:
                c.segment((x0 + i, y0), (x0 + i, y0 + H), color="light", width=style.GRID)
        c.polygon(BOX(x0, y0), color="ink", width=style.VECTOR)
        c.label((x0 + 2, y0), rf"A_{{{k + 1}}}", pos="below", size="scriptsize",
                color="accent" if k == HIT else "ink")
    c.text((43.1, -2.3), r"$\dots$", pos="right")
