"""D2, Chapter 11, fig:acf-ratio. The ratios a_(n+1)/a_n of the Catalan, Motzkin and Fibonacci numbers.

The method: the program computes the three sequences exactly, with C_(n+1) = 2(2n + 1) C_n/(n + 2), the Motzkin
recurrence M_n = M_(n-1) + sum M_k M_(n-2-k) and F_(n+1) = F_n + F_(n-1) with F_1 = F_2 = 1, and plots the ratios for
n = 1 to 40. It checks that the Fibonacci ratios are within 0.0005 of phi from n = 9 on (the caption says to three
digits from n = 9), and that the other two ratios increase toward 4 and 3 with the gaps 6/(n + 2) and about 9/(2n).
"""

import math

from mhb.figlib import WIDE, figure, style

N = 40
PHI = (1 + math.sqrt(5)) / 2
C = [1]
for n in range(N + 1):
    C.append(C[-1] * 2 * (2 * n + 1) // (n + 2))
M = [1]
for n in range(1, N + 2):
    M.append(M[n - 1] + sum(M[k] * M[n - 2 - k] for k in range(n - 1)))
F = [0, 1, 1]
for n in range(3, N + 2):
    F.append(F[-1] + F[-2])
assert C[:6] == [1, 1, 2, 5, 14, 42] and M[:7] == [1, 1, 2, 4, 9, 21, 51]
RC = [C[n + 1] / C[n] for n in range(1, N + 1)]
RM = [M[n + 1] / M[n] for n in range(1, N + 1)]
RF = [F[n + 1] / F[n] for n in range(1, N + 1)]
assert all(abs(r - PHI) < 5e-4 for r in RF[8:]) and abs(RF[7] - PHI) > 5e-4
assert all(a < b < 4 for a, b in zip(RC, RC[1:])) and all(a < b < 3 for a, b in zip(RM[2:], RM[3:]))
assert abs(4 - RC[-1] - 6 / 42) < 1e-9 and abs((3 - RM[-1]) * 40 - 4.5) < 0.6

ALT = ("A chart with n from 1 to 40 across and the ratio of consecutive terms up the side, from 0 to 4.5. Three "
       "series of points: the Catalan ratios rise from 2 toward the dashed line at 4, the Motzkin ratios rise toward "
       "the dashed line at 3, and the Fibonacci ratios jump around 1.6 for the first few n and then sit on the "
       "dashed line at the golden ratio 1.618. The first two approach their lines slowly, still about 0.1 below at "
       "n = 40.")


@figure("d2-acf-ratio", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def ratio(c):
    c.axes(0, N + 1, 0, 4.5, xlabel="n", ylabel=r"a_{n+1}/a_n", xticks=[1, 10, 20, 30, 40],
           yticks=[0, 1, 2, 3, 4])
    for rs, lim, col, name in ((RC, 4, "series1", "Catalan"), (RM, 3, "series2", "Motzkin"),
                               (RF, PHI, "series3", "Fibonacci")):
        c.segment((0, lim), (N + 1, lim), color=col, dash="dashed", width=style.CTRL)
        for n, r in enumerate(rs, start=1):
            c.point((n, r), color=col, r=1.2)
        c.text((N - 6, lim), name, pos="below", size="footnotesize", color=col)
    c.label((0, PHI), r"\varphi", pos="left", size="footnotesize", color="series3")
