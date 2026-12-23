"""T5, Chapter 7, fig:lrmg-opening. The four conjugates of a root of unity of order 8 over Q_2 as the ends of a tree.

The program computes the valuation of zeta^a - zeta^b in Z[zeta] from its norm, which is a power of 2.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure


def valuation(a, b):
    """v_L(zeta^a - zeta^b): the exponent of 2 in the norm to Q."""
    roots = np.exp(2j * np.pi * np.array([1, 3, 5, 7]) / 8)
    norm = abs(np.prod(roots ** a - roots ** b))
    exponent = np.log2(norm)
    assert abs(exponent - np.rint(exponent)) < 1e-6
    return int(np.rint(exponent))


ENDS = {1: 1.65, 5: 0.65, 3: -0.65, 7: -1.65}
for a, b in itertools.combinations(ENDS, 2):
    assert valuation(a, b) == (4 if (a - b) % 8 == 4 else 2)

ALT = ("A tree that grows from left to right over the levels 0 to 6. One line runs from level 0 to level 2. There it "
       "splits into two branches. The upper one splits at level 4 into the ends zeta and zeta^5, and the lower one "
       "splits at level 4 into the ends zeta^3 and zeta^7.")


@figure("t5-lrmg-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.4, 7.2, -2.75, 2.15)
    for n in range(7):
        c.segment((n, -2.05), (n, 1.95), color="light", width=0.5)
        c.label((n, -2.4), str(n), pos="center", size="footnotesize", color="muted", gap=0)
    c.label((-0.35, -2.4), "v_L", pos="left", size="footnotesize", color="muted", gap=0)
    c.segment((0, 0), (2, 0), color="ink", width=1.1)
    for pair, y in (((1, 5), 1.15), ((3, 7), -1.15)):
        c.segment((2, 0), (3, y), color="ink", width=1.1)
        c.segment((3, y), (4, y), color="ink", width=1.1)
        for a in pair:
            c.segment((4, y), (5, ENDS[a]), color="accent", width=1.1)
            c.segment((5, ENDS[a]), (6, ENDS[a]), color="accent", width=1.1)
            c.label((6.12, ENDS[a]), r"\zeta" if a == 1 else rf"\zeta^{a}", pos="right", size="small")
        c.point((4, y), color="accent")
    c.point((2, 0), color="ink")
