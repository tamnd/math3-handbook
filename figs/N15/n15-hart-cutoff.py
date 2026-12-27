"""N15, Chapter 2, fig:hart-cutoff. The sets in the proof of the extension theorem.

The program checks that the sets lie in each other with a positive distance: K, the set with chi = 1, the support of
chi, and Omega.
"""

import numpy as np

from mhb.figlib import WIDE, figure

t = np.linspace(0, 2 * np.pi, 181)
E = np.column_stack([np.cos(t), np.sin(t)])
OMEGA = E * [2.5, 1.45] * (1 + 0.05 * np.cos(3 * t) + 0.04 * np.sin(2 * t))[:, None]
SUPP = E * [1.55, 1.0] * (1 + 0.04 * np.sin(3 * t))[:, None] + [-0.35, 0]
ONE = E * [1.02, 0.62] + [-0.35, 0]
K = E * [0.62, 0.32] * (1 + 0.1 * np.cos(2 * t + 1))[:, None] + [-0.35, 0]


def polar(p):
    """The angle and the distance of the points p from the middle of K."""
    v = p - [-0.35, 0]
    return np.arctan2(v[:, 1], v[:, 0]), np.hypot(v[:, 0], v[:, 1])


for small, big in ((K, ONE), (ONE, SUPP), (SUPP, OMEGA)):
    (a, r), (b, s) = polar(small), polar(big)
    assert np.all(r + 0.1 < np.interp(a, b, s, period=2 * np.pi))

ALT = ("Four sets, one inside the other. The large light set is Omega. In it lies a shaded set, the support of chi, and "
       "in this a second curve. Between the two curves the label says 0 at most chi at most 1. Inside the second curve "
       "chi is 1, and there lies the dark set K. In the light part the label says F = f.")


@figure("n15-hart-cutoff", size=(WIDE, 2.5), alt=ALT)
def cutoff(c):
    c.path(OMEGA, closed=True, color="accent", width=1.1, fill="accent!12")
    c.path(SUPP, closed=True, color="accent", width=0.9, fill="accent!32")
    c.path(ONE, closed=True, color="accent", width=0.9, dash="dashed", fill="accent!20")
    c.path(K, closed=True, color="ink", width=0.8, fill="ink!55")
    c.label((-0.35, 0), "K", pos="center", color="white")
    c.label((-0.35, 0.46), r"\chi = 1", pos="center", size="footnotesize")
    c.label((-0.35, -0.8), r"0 \le \chi \le 1", pos="center", size="footnotesize")
    c.label((1.72, 0.25), r"\chi = 0", pos="center", size="footnotesize")
    c.label((1.72, -0.15), "F = f", pos="center", size="footnotesize")
    c.label((2.1, 1.2), r"\Omega", pos="center")
