"""P3, Chapter 12, fig:mkv-thinning. Thinning one Poisson process and merging two.

numpy seed 5. Panel (a) draws the arrivals of a process of rate 5 on [0, 4] in the top row, and sends each to the
second row with probability 0.3 and to the third row otherwise, by independent coins. Panel (b) draws processes
of rates 1 and 2 on [0, 4] in the top rows and their union in the bottom row. The program checks that the rows
of panel (a) split the top row and that the bottom row of panel (b) is the union of the two rows above it.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)
T = 4.0


def arrivals(lam):
    t = np.cumsum(rng.exponential(1 / lam, int(3 * lam * T + 30)))
    assert t[-1] > T
    return t[t <= T]


TOP = arrivals(5.0)
COIN = rng.random(len(TOP)) < 0.3
KEEP, REST = TOP[COIN], TOP[~COIN]
ONE, TWO = arrivals(1.0), arrivals(2.0)
BOTH = np.sort(np.concatenate([ONE, TWO]))
assert len(KEEP) + len(REST) == len(TOP) and len(BOTH) == len(ONE) + len(TWO)

ALT = ("Two panels of dots on three horizontal lines over a time axis from 0 to 4. (a) The top line holds many "
       "dots; each one drops either to the middle line or to the bottom line, and the middle line holds fewer. "
       "(b) The top two lines hold dots of two colours, and the bottom line holds all of them together.")


def row(c, y, t, color, name):
    c.segment((0, y), (T, y), color="muted", width=0.4)
    for s in t:
        c.point((float(s), y), color=color, r=1.5)
    c.label((T + 0.1, y), name, pos="right", size="scriptsize")


@figure("p3-mkv-thinning", size=(FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def thinning(a, b):
    a.view(-0.1, T + 0.9, -0.5, 2.4)
    row(a, 2, TOP, "series1", r"\lambda = 5")
    row(a, 1, KEEP, "series2", r"p\lambda")
    row(a, 0, REST, "series3", r"(1-p)\lambda")
    for s, k in zip(TOP, COIN):
        a.segment((float(s), 1.88), (float(s), 1.12 if k else 0.12), color="light", width=0.3)
    a.caption = r"thinning with $p = 0.3$"
    b.view(-0.1, T + 0.9, -0.5, 2.4)
    row(b, 2, ONE, "series2", r"\lambda_1 = 1")
    row(b, 1, TWO, "series3", r"\lambda_2 = 2")
    b.segment((0, 0), (T, 0), color="muted", width=0.4)
    for s in ONE:
        b.point((float(s), 0), color="series2", r=1.5)
    for s in TWO:
        b.point((float(s), 0), color="series3", r=1.5)
    b.label((T + 0.1, 0), r"\lambda_1 + \lambda_2", pos="right", size="scriptsize")
    b.caption = r"superposition"
