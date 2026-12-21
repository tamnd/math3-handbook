"""G5, Chapter 12, fig:lef-counts. The growth of the periodic points of the cat map.

N_n = |det(I - A^n)| for A = [[2, 1], [1, 1]] and n = 1, ..., 20, computed with exact integer matrix powers. The plot
shows N_n on a logarithmic scale as dots against n, and the line of lambda^n with lambda = (3 + sqrt 5)/2 = phi^2. The program
checks N_n = l_(2n) - 2 for the Lucas numbers l_0 = 2, l_1 = 1, l_(m+1) = l_m + l_(m-1), the first values 1, 5, 16,
45, 121, the value N_20 = 228826125, and that log N_n differs from n log lambda by less than 0.5 for n >= 2.
"""

import math

from mhb.figlib import FULL, figure


def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


A = [[2, 1], [1, 1]]
N, P = [], [[1, 0], [0, 1]]
for n in range(1, 21):
    P = mul(P, A)
    N.append(abs((1 - P[0][0]) * (1 - P[1][1]) - P[0][1] * P[1][0]))
L = [2, 1]
while len(L) <= 40:
    L.append(L[-1] + L[-2])
assert N == [L[2 * n] - 2 for n in range(1, 21)]
assert N[:5] == [1, 5, 16, 45, 121] and N[19] == 228826125
LAM = (3 + math.sqrt(5)) / 2
PHI = (1 + math.sqrt(5)) / 2
assert abs(LAM - PHI ** 2) < 1e-12
for n in range(2, 21):
    assert abs(math.log(N[n - 1]) - n * math.log(LAM)) < 0.5

ALT = ("A plot with n from one to twenty across and the count on a logarithmic scale up to ten to the ninth. "
       "Twenty dots climb almost on a straight line of slope log lambda; the first dot, at one, lies a little "
       "below the line.")


@figure("g5-lef-counts", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def plot(ax):
    ax.axes(0, 21, 0, 9.2, xlabel="n", ylabel="N_n", xticks=[1, 5, 10, 15, 20],
            yticks=[0, 3, 6, 9], yticklabels=["1", "10^3", "10^6", "10^9"], zero="")
    ax.segment((0, 0), (21, 21 * math.log10(LAM)), color="muted", width=0.6, dash="dashed")
    for n, v in enumerate(N, start=1):
        ax.point((n, math.log10(v)), r=1.8, color="accent")
    ax.label((20, math.log10(N[19])), "N_{20}", pos="right", size="footnotesize")
    ax.label((14, 14 * math.log10(LAM)), r"\lambda^n", pos="below right", size="footnotesize")
