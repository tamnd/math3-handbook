"""P2, Chapter 8, fig:perm-sign (02-perm-sign.md). The null law Bin(20, 1/2) of the sign count and its rejection region.

The probabilities C(20, k) / 2^20 are exact. The two-sided test rejects for S <= 5 or S >= 15, the widest region of
the form S <= c or S >= 20 - c whose probability is at most 0.05. The program checks the level 0.0414 of this region
and that adding S = 6 and S = 14 would raise it to 0.115.
"""

from math import comb

from mhb.figlib import FULL, figure, style

N = 20
P = [comb(N, k) / 2 ** N for k in range(N + 1)]
LEVEL = sum(P[k] for k in range(N + 1) if k <= 5 or k >= 15)
assert abs(LEVEL - 0.0414) < 5e-5
assert abs(LEVEL + P[6] + P[14] - 0.115) < 5e-4

ALT = ("A bar chart of the binomial probabilities for 0 to 20 successes with probability one half, symmetric about "
       "10, where the bar has height 0.176. The bars at 5 or fewer and at 15 or more are dark and very short; the "
       "bars from 6 to 14 are light.")


@figure("p2-perm-sign", size=(FULL, 1.9), aspect="auto", alt=ALT)
def sign(a):
    a.axes(-0.8, 20.8, 0, 19, xlabel="k", ylabel="P(S = k)", xticks=[0, 5, 10, 15, 20], yticks=[5, 10, 15],
           yticklabels=["0.05", "0.10", "0.15"], origin=(-0.8, 0), zero="", over=0.5)
    for k, p in enumerate(P):
        p = 100 * p
        dark = k <= 5 or k >= 15
        a.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, p), (k - 0.35, p)], color="accent",
                 k=0.25 if dark else 0.8, edge="accent", width=style.CTRL)
    a.label((2.5, 3), r"\text{reject}", pos="above", size="scriptsize")
    a.label((17.5, 3), r"\text{reject}", pos="above", size="scriptsize")
