"""N6, Chapter 6, fig:mct-tails. The tail functions of two sequences on (0, 1].

For the spikes t_n = n 1_(0, 1/n), the tail tau(M) = sup_n of the mass of t_n above M is 1 for every M. For
u_n = (n + 1) 1_(1/(n+1), 1/n], tau(M) = 1/floor(M) for M >= 1 and 1 for M < 1. The first is drawn dashed in the
first series colour and the second solid in the second series colour.

The program computes both tails from the definition for n up to 2000 and checks the formulas.
"""

import math

from mhb.figlib import FULL, figure

NMAX = 2000


def tail_spikes(M):
    return max((1.0 if n > M else 0.0) for n in range(1, NMAX))


def tail_u(M):
    return max((1 / n if n + 1 > M else 0.0) for n in range(1, NMAX))


for i in range(0, 800):
    M = i / 100
    assert tail_spikes(M) == 1.0
    want = 1.0 if M < 1 else 1 / math.floor(M)
    assert abs(tail_u(M) - want) < 1e-12

ALT = ("A horizontal dashed line at height 1 for the spikes, and a decreasing staircase for the sequence u_n: height "
       "1 up to M = 2, then one half, one third and so on, down to one seventh at M = 7.")


@figure("n6-mct-tails", size=(FULL * 0.75, 2.0), aspect="auto", alt=ALT)
def tails(p):
    p.axes(0, 8.2, 0, 1.3, xlabel="M", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[0.5, 1], over=0.2)
    p.path([(0, 1), (8, 1)], color="series1", width=1.2, dash="dashed")
    pts = [(0, 1.0)]
    for k in range(2, 9):
        pts += [(k, 1 / (k - 1)), (k, 1 / k)]
    pts += [(8.0, 1 / 8)]
    p.path(pts, color="series2", width=1.2)
    p.label((5.5, 1), r"\text{spikes } t_n", pos="above", size="footnotesize", color="series1")
    p.label((3.5, 1 / 3), "u_n", pos="above", size="footnotesize", color="series2")
