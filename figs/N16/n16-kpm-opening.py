"""N16, Chapter 7, fig:kpm-opening. The correlations of three sequences of 1 and -1 for 0 <= n <= 64.

Left: the rotation by (sqrt(5) - 1)/2, with gamma(n) = 1 - 4 delta. Middle: coin tosses, with gamma(n) = 0 for n >= 1.
Right: the Thue-Morse sequence, with the two rules for gamma(2n) and gamma(2n + 1). The program asserts the first
values as fractions and compares the left and the right list with the means along 2^15 terms of the sequences.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 64
ALPHA = (math.sqrt(5) - 1) / 2
ROTATION = [1 - 4 * abs(n * ALPHA - round(n * ALPHA)) for n in range(N + 1)]
COIN = [1.0] + [0.0] * N
G = [Fraction(1), Fraction(-1, 3)]
for i in range(2, N + 1):
    k = i // 2
    G.append(G[k] if i % 2 == 0 else -(G[k] + G[k + 1]) / 2)
assert G[:9] == [Fraction(a, 3) for a in (3, -1, -1, 1, -1, 0, 1, 0, -1)]
PARITY = [float(g) for g in G]
M = 1 << 15
S = [1 if (k * ALPHA) % 1 < 0.5 else -1 for k in range(M + N)]
P = [1 - 2 * (bin(k).count("1") % 2) for k in range(M + N)]
for n in range(N + 1):
    assert abs(sum(S[k + n] * S[k] for k in range(M)) / M - ROTATION[n]) < 2e-3
    assert abs(sum(P[k + n] * P[k] for k in range(M)) / M - PARITY[n]) < 5e-3

ALT = ("Three charts of vertical bars over n from 0 to 64. Left, the bars go up and down between about -0.98 and 1 and "
       "come close to 1 several times. Middle, one bar of height 1 at n = 0 and dots at height 0 after it. Right, "
       "bars between -1/3 and 1/3 that follow no simple period.")


@figure("n16-kpm-opening", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    for p, v in zip((a, b, c), (ROTATION, COIN, PARITY)):
        p.axes(0, 66, -1.1, 1.1, xlabel="n", ylabel=r"\gamma(n)", xticks=[16, 32, 48, 64],
               xticklabels=["16", "32", "48", "64"], yticks=[-1, 0, 1], yticklabels=["-1", "0", "1"],
               origin=(0, -1.1), zero="", over=0.0)
        p.segment((0, 0), (65, 0), color="muted", width=0.4)
        for n, h in enumerate(v):
            if abs(h) > 1e-9:
                p.segment((n, 0), (n, h), color="accent", width=0.7)
            p.point((n, h), color="accent", r=0.8)
