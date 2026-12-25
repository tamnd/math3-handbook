"""D14, Chapter 5, fig:bppr-eigenvalues. The largest absolute value of an eigenvalue of G_n other than the first.

The program makes the adjacency matrix of def:bppr-gabber-galil for n = 2, ..., 40 and computes all its eigenvalues.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LAST = 40


def other(n):
    x, y = (k.ravel() for k in np.meshgrid(np.arange(n), np.arange(n), indexing="ij"))
    a = np.zeros((n * n, n * n))
    for k in (2 * y, -2 * y, 2 * y + 1, -2 * y - 1):
        np.add.at(a, (x * n + y, (x + k) % n * n + y), 1)
    for k in (2 * x, -2 * x, 2 * x + 1, -2 * x - 1):
        np.add.at(a, (x * n + y, x * n + (y + k) % n), 1)
    assert (a == a.T).all() and (a.sum(axis=1) == 8).all()
    mu = np.linalg.eigvalsh(a)
    assert abs(mu[-1] - 8) < 1e-9
    return max(-mu[0], mu[-2])


VALUES = {n: other(n) for n in range(2, LAST + 1)}
assert all(v < 5 * 2**0.5 for v in VALUES.values())
for size, value in ((2, 4.0), (3, 4.606), (5, 5.325), (10, 5.894), (20, 6.145), (40, 6.356)):
    assert abs(VALUES[size] - value) < 6e-4

ALT = ("A graph with n from 2 to 40 on the horizontal axis and values from 4 to 8 on the vertical axis. The dots"
       " start at 4 for n = 2, rise fast to about 5.8 for n = 7, fall a little, and then rise slowly to 6.36 for"
       " n = 40. They stay below the dashed line at 7.07 and the solid line at 8. A dotted line is at 5.29.")


@figure("d14-bppr-eigenvalues", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def eigenvalues(c):
    c.axes(0, LAST + 1, 3.5, 8, xlabel="n", ylabel="", xticks=[2, 10, 20, 30, 40], yticks=[4, 5, 6, 7, 8], origin=(0, 3.5),
           zero="", over=0.3)
    for y, dash, words in ((8, "solid", "d = 8"), (5 * 2**0.5, "dashed", r"5 \sqrt 2"), (2 * 7**0.5, "dotted", r"2 \sqrt 7")):
        c.segment((0, y), (LAST + 1, y), dash=dash, width=0.8)
        c.label((LAST + 1, y), words, pos="right", size="footnotesize")
    c.scatter(list(VALUES.items()), color="accent", r=1.5)
