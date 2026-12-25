"""P7, Chapter 1, fig:smod-ten-counts. Ten counts of a detector, and three new sets of counts with the same sum.

Each new set throws 36 particles into ten seconds with equal chances, from a generator with a fixed seed. The program
checks that each set has the sum 36 and that the sets are different.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

DATA = [4, 2, 5, 3, 6, 1, 4, 3, 5, 3]
RNG = np.random.default_rng(3)
SETS = [DATA] + [list(map(int, np.bincount(RNG.integers(0, 10, 36), minlength=10))) for _ in range(3)]
assert all(len(s) == 10 and sum(s) == 36 for s in SETS)
assert len({tuple(s) for s in SETS}) == 4
TOP = 9
assert max(map(max, SETS)) <= TOP

ALT = ("Four bar charts of ten counts each, with the sum 36 in every chart. The first shows the data "
       f"{', '.join(map(str, SETS[0]))}. The other three show new counts: {', '.join(map(str, SETS[1]))}; then "
       f"{', '.join(map(str, SETS[2]))}; then {', '.join(map(str, SETS[3]))}.")


@figure("p7-smod-ten-counts", size=(FULL, 1.5), panels=4, share=False, aspect="auto", alt=ALT)
def ten_counts(a, b, c, d):
    for k, (p, s) in enumerate(zip((a, b, c, d), SETS)):
        color = "ink" if k == 0 else "accent"
        p.axes(0, 10.7, 0, TOP, xlabel="", ylabel="", xticks=[1, 5, 10], yticks=[3, 6, 9], zero="", over=0.3)
        for i, v in enumerate(s, start=1):
            if v:
                p.polygon([(i - 0.36, 0), (i + 0.36, 0), (i + 0.36, v), (i - 0.36, v)], fill=tint(color, 0.6),
                          color=color, width=0.6)
        p.caption = "the data" if k == 0 else "new counts"
