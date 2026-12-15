"""N2, Chapter 11, fig:cov-ball-volumes.

(a) The volume omega_n of the unit ball in R^n for n = 1, ..., 20, with its peak at n = 5. (b) The share
omega_n / 2^n of the cube [-1, 1]^n that the ball fills, on a logarithmic scale.

The method: the program computes omega_n by the recursion omega_n = (2 pi / n) omega_(n-2) and checks it against the
gamma formula pi^(n/2) / Gamma(n/2 + 1), that the largest value is at n = 5, and the shares 0.0025 at n = 10 and
2.5e-8 at n = 20. Panel (b) plots log10 of the share.
"""

import math

from mhb.figlib import FULL, figure

N = list(range(1, 21))
W = {0: 1.0, 1: 2.0}
for n in range(2, 21):
    W[n] = 2 * math.pi / n * W[n - 2]
for n in N:
    assert abs(W[n] - math.pi ** (n / 2) / math.gamma(n / 2 + 1)) < 1e-12 * W[n]
assert max(N, key=lambda n: W[n]) == 5
SHARE = {n: W[n] / 2 ** n for n in N}
assert abs(SHARE[10] - 0.0025) < 0.00005 and abs(SHARE[20] - 2.5e-8) < 0.05e-8
ALT = ("Two plots against the dimension n from 1 to 20. Left: dots for the volume of the unit ball, 2, 3.14, 4.19, "
       "4.93, 5.26, then falling to about 0.03 at n = 20, with the peak at n = 5 marked. Right: dots for the share "
       "of the cube that the ball fills, on a logarithmic scale from 1 down to 10 to the minus 8; the dots fall "
       "along a curve that bends down, through about 0.0025 at n = 10.")


@figure("n2-ball-volumes", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def ball_volumes(a, b):
    a.axes(0, 20.5, 0, 6, xlabel="n", ylabel=r"\omega_n", xticks=(5, 10, 15, 20), yticks=(1, 2, 3, 4, 5),
           grid=True, over=0.8)
    for n in N:
        a.point((n, W[n]), color="accent", r=1.6)
    a.label((5, W[5]), r"\omega_5 \approx 5.26", pos="above right", size="small")
    a.caption = r"the volume $\omega_n$"
    b.axes(0, 20.5, -8.5, 0.5, xlabel="n", ylabel="", xticks=(5, 10, 15, 20), yticks=(0, -2, -4, -6, -8),
           yticklabels=("1", "10^{-2}", "10^{-4}", "10^{-6}", "10^{-8}"), grid=True, origin=(0, -8.5), over=0.8)
    for n in N:
        b.point((n, math.log10(SHARE[n])), color="accent", r=1.6)
    b.caption = r"the share $\omega_n / 2^n$ of the cube"
