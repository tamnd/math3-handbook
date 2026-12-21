"""N7, Chapter 7, fig:wtop-goldstine. The sums s_n in the unit ball of c_0 approximate the constant sequence 1.

The point s_n = e_1 + ... + e_n of c_0 has the norm 1. The constant sequence 1 lies in the unit ball of l^infty and
not in c_0. For a in l^1 with a_k = 2^(-k), the pairing of s_n with a is 1 - 2^(-n), and it tends to the sum 1 of the
a_k, which is the pairing of 1 with a. The left panel draws s_1, s_4 and s_12 on the places 1 to 16. The right panel
draws the pairings for n = 1 to 12. The program checks these values.
"""

from mhb.figlib import FULL, figure

NS = (1, 4, 12)
PLACES = 16
NMAX = 12


def pair(n):
    return sum(2.0 ** -k for k in range(1, n + 1))


for n in range(1, 40):
    assert abs(pair(n) - (1 - 2.0 ** -n)) < 1e-15
assert abs(sum(2.0 ** -k for k in range(1, 60)) - 1) < 1e-15

ALT = ("Two panels. Left: on the places 1 to 16, thin bars of height 1 side by side: one bar for s_1, four for "
       "s_4 and twelve for s_12, and a dashed line at height 1 over all places for the constant sequence. "
       "Right: for n from 1 to 12, dots for the pairings 1 - 2^(-n), which rise to the dashed line at height 1.")


@figure("n7-wtop-goldstine", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def goldstine(left, right):
    left.axes(0, PLACES + 0.8, 0, 1.3, xlabel="k", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[1], over=0.3,
              zero="")
    left.segment((0.5, 1), (PLACES + 0.6, 1), color="muted", width=0.6, dash="dashed")
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        dx = 0.27 * (i - 1)
        for k in range(1, n + 1):
            left.segment((k + dx, 0), (k + dx, 1), color=col, width=1.1)
        left.label((n + dx, 1), f"s_{{{n}}}", pos="above", size="scriptsize", color=col, gap=2)
    left.label((15, 1), r"\mathbf{1}", pos="above", size="scriptsize", color="muted", gap=2)
    left.caption = r"$s_1$, $s_4$, $s_{12}$ and $\mathbf{1}$"
    right.axes(0, NMAX + 0.8, 0, 1.25, xlabel="n", ylabel="", xticks=[1, 4, 8, 12], yticks=[0.5, 1], over=0.3,
               zero="")
    right.segment((0, 1), (NMAX + 0.8, 1), color="muted", width=0.5, dash="dashed")
    for n in range(1, NMAX + 1):
        right.point((n, pair(n)), r=1.4, color="series1")
    right.label((2, pair(2)), r"\sum_{k \le n} 2^{-k}", pos="below right", size="scriptsize", color="series1",
                gap=3)
    right.caption = r"the pairings of $s_n$ with $a_k = 2^{-k}$"
