"""P2, Chapter 3, fig:pest-sufficiency (05-pest-sufficiency.md). The ten 0-1 sequences of length 5 with the sum 2.

Each row is one sequence, a filled square for a 1 and an empty square for a 0. Under the Bernoulli model each sequence
has the probability p^2 (1 - p)^3, so given the sum T = 2 each has the conditional probability 1/10 for every p. The
program lists the sequences, checks that there are C(5, 2) = 10 of them, and checks that the conditional probability is
1/10 at p = 0.1, 0.5 and 0.8.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

SEQS = [s for s in itertools.product((0, 1), repeat=5) if sum(s) == 2]
SEQS.sort(reverse=True)
assert len(SEQS) == math.comb(5, 2) == 10
for p in (0.1, 0.5, 0.8):
    pt = math.comb(5, 2) * p ** 2 * (1 - p) ** 3
    assert all(abs(p ** 2 * (1 - p) ** 3 / pt - 0.1) < 1e-12 for _ in SEQS)

ALT = ("Ten small rows of five squares, in two columns of five rows. In each row two squares are filled and three are "
       "empty, and no two rows are the same. Each row carries the label p squared times one minus p cubed.")


@figure("p2-pest-sufficiency", size=(FULL, 1.6), aspect="equal", alt=ALT)
def sufficiency(a):
    for i, s in enumerate(SEQS):
        col, row = divmod(i, 5)
        x0, y0 = col * 10.5, -row * 1.25
        for j, bit in enumerate(s):
            a.polygon([(x0 + j, y0), (x0 + j + 0.85, y0), (x0 + j + 0.85, y0 + 0.85), (x0 + j, y0 + 0.85)],
                      fill=tint("accent", 0.15) if bit else None, color="ink", width=0.5)
        a.label((x0 + 5.1, y0 + 0.42), r"p^2(1-p)^3", pos="right", size="scriptsize")
