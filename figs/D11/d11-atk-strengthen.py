"""D11, Chapter 1, fig:atk-strengthen. The partial sums of 1/k^2 under the stronger bound 2 - 1/n.

The dots in the accent are the sums s(n) = 1 + 1/4 + ... + 1/n^2 for n = 1 to 12; the hollow dots are 2 - 1/n. The
dashed line is the weak bound 2. The method: the program computes both lists with exact fractions and checks that
s(n) <= 2 - 1/n for every n shown, with equality only at n = 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = 12
SUMS, BOUND = [], []
s = Fraction(0)
for n in range(1, N + 1):
    s += Fraction(1, n * n)
    SUMS.append(s)
    BOUND.append(2 - Fraction(1, n))
assert all(a <= b for a, b in zip(SUMS, BOUND)) and SUMS[0] == BOUND[0] and all(a < b for a, b in zip(SUMS[1:], BOUND[1:]))

X, Y = 0.36, 1.6
ALT = ("A plot with n from 1 to 12 across. Filled dots in the accent colour show the partial sums 1, 1.25, 1.36 and "
       "so on, rising slowly. Hollow dots show 2 - 1/n, starting at 1 like the sums and then staying above them. A "
       "dashed horizontal line marks the height 2.")


@figure("d11-atk-strengthen", size=(FULL, 1.9), alt=ALT)
def strengthen(c):
    c.axes(0, N * X, 0, 2.1 * Y, xlabel="n", ylabel="", xticks=[k * X for k in (1, 4, 8, 12)],
           xticklabels=["1", "4", "8", "12"], yticks=[Y, 2 * Y], yticklabels=["1", "2"])
    c.segment((0, 2 * Y), (N * X, 2 * Y), color="muted", width=0.5, dash="dashed")
    for n in range(1, N + 1):
        c.point((n * X, float(BOUND[n - 1]) * Y), r=1.8, hollow=True)
        c.point((n * X, float(SUMS[n - 1]) * Y), r=1.6, color="accent")
    c.label((N * X, float(BOUND[-1]) * Y), "2 - 1/n", pos="right", size="footnotesize")
    c.label((N * X, float(SUMS[-1]) * Y), r"s(n)", pos="right", color="accent", size="footnotesize")
