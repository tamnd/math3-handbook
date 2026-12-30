"""F11, Chapter 10, fig:freu-range. The stable range in the plane of n and k.

A dot for each place (n, k) with 1 <= n <= 7 and 1 <= k <= 13. Grey dots for k < n, where pi_k(S^n) is trivial;
accent dots for n <= k <= 2n - 2, the places of the stable range where the group need not be trivial; hollow dots
for k > 2n - 2, the unstable range. The line k = n and the line k = 2n - 2 are drawn and labeled.

The program checks that every grey and every accent dot lies on or below the line k = 2n - 2, and that every hollow
dot lies above it and on or above the line k = n.
"""

import numpy as np

from mhb.figlib import figure

SX, SY = 0.52, 0.205          # the length of one unit of n and of k
X0, Y0 = 0.55, 0.35           # the place of n = 0, k = 0
NMAX, KMAX = 7, 13
W, H = X0 + (NMAX + 1.7) * SX, Y0 + (KMAX + 0.9) * SY


def P(n, k):
    return (X0 + n * SX, Y0 + k * SY)


def kind(n, k):
    if k < n:
        return "trivial"
    return "stable" if k <= 2 * n - 2 else "unstable"


for n in range(1, NMAX + 1):
    for k in range(1, KMAX + 1):
        if kind(n, k) in ("trivial", "stable"):
            assert k <= 2 * n - 2
        else:
            assert k > 2 * n - 2 and k >= n

ALT = ("A grid of dots with n from 1 to 7 to the right and k from 1 to 13 upwards. Grey dots below the line k = n, "
       "filled coloured dots between the lines k = n and k = 2n - 2, and hollow dots above the line k = 2n - 2. The "
       "lines are labeled. The coloured and grey dots form the stable range, the hollow dots the unstable range.")


@figure("f11-freu-range", size=(W, H), alt=ALT)
def stable_range(c):
    c.view(0, W, 0, H)
    c.arrow(P(0, 0), P(NMAX + 0.7, 0), width=0.5, color="muted")
    c.arrow(P(0, 0), P(0, KMAX + 0.7), width=0.5, color="muted")
    c.label(P(NMAX + 0.7, 0), "n", pos="below", size="footnotesize")
    c.label(P(0, KMAX + 0.7), "k", pos="left", size="footnotesize")
    for n in (1, 4, 7):
        c.label(P(n, 0), str(n), pos="below", size="scriptsize")
    for k in (1, 6, 12):
        c.label(P(0, k), str(k), pos="left", size="scriptsize")
    c.path([P(0.6, 0.6), P(NMAX + 0.4, NMAX + 0.4)], color="ink", width=0.5)
    c.path([P(1.6, 1.2), P(NMAX + 0.25, 2 * NMAX - 1.5)], color="accent", width=0.7)
    for n in range(1, NMAX + 1):
        for k in range(1, KMAX + 1):
            t = kind(n, k)
            if t == "trivial":
                c.point(P(n, k), color="muted", r=1.1)
            elif t == "stable":
                c.point(P(n, k), color="accent", r=1.3)
            else:
                c.point(P(n, k), color="ink", hollow=True, r=1.3)
    c.label(P(NMAX + 0.4, NMAX + 0.4), "k = n", pos="right", size="scriptsize")
    c.label(P(NMAX + 0.25, 2 * NMAX - 1.5), "k = 2n - 2", pos="right", size="scriptsize", color="accent")
