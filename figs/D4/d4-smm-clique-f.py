"""D4, Chapter 3, fig:smm-clique-f. The mean number f(k) of cliques of size k in G(1000, 1/2), on a log scale.

The method: the program computes log_2 f(k) = log_2 C(1000, k) - C(k, 2) exactly from the integer C(1000, k), for
k = 1, ..., 21. It finds k_0 = 15, the largest k with f(k) >= 1, and checks f(15) = 16.96 and f(16) = 0.032. It also
checks that log_2 f(k) has its maximum 36.43 at k = 7, and that from k = 13 on each step lowers it by more than 5,
so that f(k + 1) / f(k) < 1/32 there.
"""

import math

from mhb.figlib import WIDE, figure

N = 1000
K = list(range(1, 22))
LOGF = {k: math.log2(math.comb(N, k)) - math.comb(k, 2) for k in K}
K0 = max(k for k in K if LOGF[k] >= 0)
assert K0 == 15 and round(2 ** LOGF[15], 2) == 16.96 and round(2 ** LOGF[16], 3) == 0.032
assert max(LOGF, key=LOGF.get) == 7 and round(LOGF[7], 2) == 36.43
assert all(LOGF[k] - LOGF[k + 1] > 5 for k in range(13, 21))
TWO = 2 * math.log2(N)

ALT = ("A plot of log2 of f(k), the mean number of cliques of size k in G(1000, 1/2), for k = 1 to 21. The dots rise "
       "from 9.97 at k = 1 to 36.4 at k = 7, then fall faster and faster, cross 0 between k = 15 and k = 16, and "
       "reach -66 at k = 21. The dot at k = 15 is marked as k_0, and a dashed line marks 2 log2 1000 = 19.93.")


@figure("d4-smm-clique-f", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def clique_f(c):
    c.axes(0, 21.5, -70, 40, xlabel="k", ylabel=r"\log_2 f(k)", xticks=[5, 10, 15], yticks=[-60, -40, -20, 20, 40])
    c.polyline([(k, LOGF[k]) for k in K], color="series1", width=0.6)
    for k in K:
        c.point((k, LOGF[k]), color="series1", hollow=k != K0, r=1.8)
    c.label((K0, LOGF[K0]), "k_0", pos="above right", size="footnotesize")
    c.segment((TWO, -70), (TWO, 40), color="muted", dash="dashed", width=0.6)
    c.label((TWO, 40), r"2 \log_2 n", pos="right", size="footnotesize")
