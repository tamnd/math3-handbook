"""G25, Chapter 5, fig:fnpl-code. The p-rank of P2(F_q) for q = p^e at most 9.

The dots are the ranks that the program of examples/G25/finiteplanes computes (TestRanks). The rings are the
numbers (q^2 + q + 2)/2 of the theorem for e = 1. The program checks the ranks against the formula
binom(p + 1, 2)^e + 1 of Moorhouse's notes, Theorem 21.1.
"""

from mhb.figlib import FULL, figure

QS = [(2, 2, 1), (3, 3, 1), (4, 2, 2), (5, 5, 1), (7, 7, 1), (8, 2, 3), (9, 3, 2)]
RANK = {2: 4, 3: 7, 4: 10, 5: 16, 7: 29, 8: 28, 9: 37}
for q, p, e in QS:
    assert p ** e == q and RANK[q] == (p * (p + 1) // 2) ** e + 1
    assert (e == 1) == (RANK[q] == (q * q + q + 2) // 2)

ALT = ("A chart with q = 2, 3, 4, 5, 7, 8, 9 on the horizontal axis and the numbers 0 to 50 on the vertical axis. "
       "For each q a dot shows the p-rank, 4, 7, 10, 16, 29, 28 and 37, and a ring shows (q^2 + q + 2)/2, 4, 7, 11, "
       "16, 29, 37 and 46. For q = 2, 3, 5 and 7 the dot is in the ring. For q = 4, 8 and 9 the dot is below it.")

S = 0.1


@figure("g25-fnpl-code", size=(FULL * 0.8, 2.8), alt=ALT)
def plot(a):
    xs = list(range(1, len(QS) + 1))
    a.axes(0, len(QS) + 0.5, 0, 5.0, xlabel="q", ylabel="", xticks=xs, xticklabels=[str(q) for q, _, _ in QS],
           yticks=[0, 1, 2, 3, 4, 5], yticklabels=["", "10", "20", "30", "40", "50"], zero="0")
    for x, (q, p, e) in zip(xs, QS):
        b = (q * q + q + 2) // 2
        a.circle((x, S * b), 0.16, color="ink", width=0.7)
        a.point((x, S * RANK[q]), r=2.2, color="accent")
