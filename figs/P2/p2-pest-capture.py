"""P2, Chapter 3, fig:pest-capture (01-pest-models.md). The capture-recapture model and its estimate.

A lake holds N fish. M = 50 are caught, tagged and released; later n = 40 are caught and K of them carry a tag. K has
the hypergeometric law P(K = k) = C(M, k) C(N - M, n - k)/C(N, n), with the mean n M/N. The left panel draws this law
for N = 250, with mean 8. The right panel draws the probability of the observed count k = 8 as a function of N; the
estimate n M/k = 250 sits at its top. The program checks the mean 8, the sum 1, and that the largest value of
P_N(K = 8) over N is taken at N = 249 and N = 250 (a tie, because n M/k is a whole number).
"""

import math

from mhb.figlib import FULL, figure, style

M, n, k_obs = 50, 40, 8


def hyp(k, N):
    if k < 0 or k > n or k > M or n - k > N - M:
        return 0.0
    return math.comb(M, k) * math.comb(N - M, n - k) / math.comb(N, n)


LAW = [hyp(k, 250) for k in range(n + 1)]
assert abs(sum(LAW) - 1) < 1e-12 and abs(sum(k * p for k, p in enumerate(LAW)) - 8) < 1e-12
NS = range(100, 701)
LIK = {N: hyp(k_obs, N) for N in NS}
TOP = max(LIK.values())
assert [N for N in NS if LIK[N] > TOP - 1e-12] == [249, 250] and M * n // k_obs == 250

ALT = ("Two panels. On the left, bars of the hypergeometric probabilities of the number of tagged fish in the second "
       "catch, for 0 to 20, peaked near 8. On the right, a curve of the probability of seeing exactly 8 tagged fish "
       "against the population size N from 100 to 700, rising to a peak at N = 250 and falling slowly after it.")


@figure("p2-pest-capture", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def capture(a, b):
    a.axes(0, 20, 0, 0.2, xlabel="k", ylabel=r"P(K = k)", xticks=[4, 8, 12, 16, 20], yticks=[0.1, 0.2], over=0.01,
           zero="0")
    for k in range(21):
        a.segment((k, 0), (k, LAW[k]), color="accent" if k == k_obs else "muted", width=2.0)
    b.axes(100, 700, 0, 0.2, xlabel="N", ylabel=r"P_N(K = 8)", xticks=[100, 250, 400, 550, 700], yticks=[0.1, 0.2],
           origin=(100, 0), over=0.01, zero="")
    b.curve([(N, LIK[N]) for N in NS], color="accent")
    b.segment((250, 0), (250, LIK[250]), color="ink", width=style.CTRL, dash="dashed")
    b.label((250, LIK[250]), r"\hat N = nM/k = 250", pos="right", size="scriptsize", gap=6)
