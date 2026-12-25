"""N1, Chapter 4, fig:ser-alternating-zigzag. The partial sums of 1 - 1/2 + 1/3 - 1/4 + ... close in on the sum.

The odd partial sums s_1 > s_3 > s_5 > ... come down, the even ones s_2 < s_4 < ... go up, and the sum L = ln 2
(about 0.6931; Chapter 16 defines ln) lies between any two neighbours. The brace at n = 6 shows the bound
|L - s_6| <= a_7 = 1/7 of the alternating series test. The program checks the order of the sums in fractions and that
L lies between s_n and s_(n+1) for each n drawn.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure, style

N = 16
S = []
s = Fraction(0)
for k in range(1, N + 2):
    s += Fraction((-1) ** (k + 1), k)
    S.append(s)
L = math.log(2)
for n in range(N):
    lo, hi = sorted((float(S[n]), float(S[n + 1])))
    assert lo < L < hi
assert all(S[2 * i] > S[2 * i + 2] for i in range((N - 1) // 2)) and all(S[2 * i + 1] < S[2 * i + 3] for i in range((N - 2) // 2))


@figure("n1-alternating-zigzag", size=(WIDE, 2.3), aspect="auto", alt="Sixteen partial sums s_n that jump up and down around a dashed level line L, with jumps that shrink. The filled points for odd n lie above the line and fall toward it, the open points for even n lie below it and rise toward it. A brace between the sixth and the seventh point has the label a_7: it is the length of this jump.")
def zigzag(c):
    c.axes(0, N + 0.6, 0.4, 1.05, xlabel="n", ylabel="s_n", xticks=[1, 4, 8, 12, 16], yticks=[0.5, L, 1],
           yticklabels=["0.5", r"$L$", "1"], origin=(0, 0.4), zero="")
    c.segment((0, L), (N + 0.6, L), color="muted", width=style.CTRL, dash="dashed")
    pts = [(k, float(S[k - 1])) for k in range(1, N + 1)]
    c.polyline(pts, color="accent", width=style.VECTOR)
    for k, y in pts:
        c.point((k, y), color="accent", hollow=(k % 2 == 0), r=1.6)
    c.brace((6.35, float(S[5])), (6.35, float(S[6])))
    c.label((6.25, (float(S[6]) + 2 * L) / 3 + 0.02), r"a_7", pos="left", size="footnotesize")
