"""S18, Chapter 10, fig:hlf-atoms (02-hlf-half-life.md).

Four 8 x 8 grids of atoms. In panel k (k = 0..3) the atoms that remain (white) number 64 / 2^k; the others are grey.
The decayed atoms are chosen at random with a fixed seed, each later set inside the earlier one.
"""
import random

from mhb.figlib import FULL, figure

rng = random.Random(10)
CELLS = [(i, j) for i in range(8) for j in range(8)]
order = CELLS[:]
rng.shuffle(order)
ALIVE = [set(order[:64 >> k]) for k in range(4)]
assert [len(s) for s in ALIVE] == [64, 32, 16, 8]
assert all(ALIVE[k + 1] <= ALIVE[k] for k in range(3))
CAPS = ["start: 64", "1 half-life: 32", "2 half-lives: 16", "3 half-lives: 8"]


@figure("s18-hlf-atoms", size=(FULL, 1.6), panels=4, share=False, aspect="equal", alt="Four square grids of 64 small circles. In the first all 64 are white. In the second 32 are white and 32 grey, in the third 16 white, and in the fourth 8 white. The white circles are scattered at random.")
def fig(*cs):
    for k, c in enumerate(cs):
        c.view(-0.6, 7.6, -0.6, 7.6)
        for (i, j) in CELLS:
            if (i, j) in ALIVE[k]:
                c.point((i, j), hollow=True, r=2.6)
            else:
                c.point((i, j), color="muted", r=2.6)
        c.caption = CAPS[k]
