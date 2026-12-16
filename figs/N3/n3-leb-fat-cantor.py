"""N3, Chapter 13, fig:leb-fat-cantor.

(a) The stages S_0, ..., S_4 of the fat Cantor set: S_0 = [0, 1], and S_k comes from S_(k-1) by removing the open
middle interval of length 4^(-k) from each of its 2^(k-1) intervals. The lengths are 1, 3/4, 5/8, 9/16, 17/32.
(b) The total length beta_n of the bad cells of the indicator of S for the n = 2^4, 2^6, ..., 2^16 equal cells of
[0, 1] with eps = 1/2. A cell is bad when it meets both S and its complement, so the oscillation of 1_S on it is 1.

The method: the program builds S_k exactly for k up to 9, which is enough for cells of length 2^(-16), and counts
a cell as good when it lies inside one removed open interval. It checks the stage lengths, the closed form
beta_n = 1/2 + 2/sqrt(n) - 2/n, and the values 0.5605 and 0.5078 quoted in the text.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def stages(kmax):
    out = [[(Fr(0), Fr(1))]]
    for k in range(1, kmax + 1):
        g = Fr(1, 4 ** k)
        nxt = []
        for lo, hi in out[-1]:
            m = (lo + hi) / 2
            nxt += [(lo, m - g / 2), (m + g / 2, hi)]
        out.append(nxt)
    return out


ST = stages(9)
assert [sum(hi - lo for lo, hi in s) for s in ST[:5]] == [1, Fr(3, 4), Fr(5, 8), Fr(9, 16), Fr(17, 32)]
GAPS = [(ST[k][2 * i][1], ST[k][2 * i + 1][0]) for k in range(1, 10) for i in range(len(ST[k - 1]))]


def beta(n):
    # A closed cell [j/n, (j+1)/n] that does not meet S lies inside one open gap; the gaps of stage 10 and later
    # are shorter than 1/n, so only the gaps of stages 1 to 9 can hold a cell. Every other cell meets S, and it
    # meets the complement too, since S contains no interval. So the bad cells are the cells inside no gap.
    good = 0
    for g0, g1 in GAPS:
        good += max(0, (math.ceil(g1 * n) - 2) - (math.floor(g0 * n) + 1) + 1)
    return (n - good) / n


NS = [2 ** e for e in range(4, 17, 2)]
BETA = [beta(n) for n in NS]
assert all(abs(b - (0.5 + 2 / math.sqrt(n) - 2 / n)) < 1e-12 for n, b in zip(NS, BETA))
assert round(BETA[3], 4) == 0.5605 and round(BETA[6], 4) == 0.5078
ALT = ("Two panels. Left: five rows of bars. The top row is the whole interval [0, 1]; each row below removes a "
       "middle piece from every bar of the row above, so the last row has 16 short bars. Right: dots that fall "
       "from about 0.88 at 16 cells towards a dashed line at height 1/2.")


@figure("n3-leb-fat-cantor", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def fat_cantor(a, b):
    a.view(-0.2, 1.05, -0.6, 4.6)
    for k in range(5):
        y = 4 - k
        for lo, hi in ST[k]:
            a.segment((float(lo), y), (float(hi), y), color="series1", width=3.0)
        a.label((-0.02, y), "S_%d" % k, pos="left", size="footnotesize")
    a.label((0, -0.35), "0", pos="center", size="footnotesize")
    a.label((1, -0.35), "1", pos="center", size="footnotesize")
    xs = list(range(4, 17, 2))
    b.axes(3, 17, 0, 1.0, xlabel="", ylabel="", xticks=[4, 8, 12, 16], yticks=[0.5, 1],
           xticklabels=["2^4", "2^8", "2^{12}", "2^{16}"], yticklabels=[r"\tfrac12", "1"])
    b.segment((3, 0.5), (17, 0.5), color="muted", width=0.6, dash="dashed")
    for x, y in zip(xs, BETA):
        b.point((x, y), r=1.6, color="series2")
    b.label((10, 0.75), r"\beta_n", size="footnotesize", color="series2")
