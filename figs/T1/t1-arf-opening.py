"""T1, Chapter 5, fig:arf-opening. The number of divisors tau(n) for n <= 100.

Each n has a bar of height tau(n). The bars of the record holders, the n with more divisors than every smaller
number, are orange: 1, 2, 4, 6, 12, 24, 36, 48, 60. The primes sit on the line tau = 2. The program computes tau by
counting divisors and checks the records.
"""

from mhb.figlib import FULL, figure

N = 100
TAU = [0] + [sum(1 for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]
REC, best = [], 0
for n in range(1, N + 1):
    if TAU[n] > best:
        best = TAU[n]
        REC.append(n)
assert REC == [1, 2, 4, 6, 12, 24, 36, 48, 60] and max(TAU) == 12

ALT = ("A bar chart of the number of divisors of n for n from 1 to 100. Most bars are low and the primes have height "
       "2. The bars rise slowly and unevenly; the record holders 1, 2, 4, 6, 12, 24, 36, 48 and 60 are orange, and "
       "the highest bars, of height 12, are at 60, 72, 84, 90 and 96.")


@figure("t1-arf-opening", size=(FULL, 2.0), alt=ALT, aspect="auto")
def bars(c):
    c.axes(0, N + 2, 0, 12.5, xlabel="n", ylabel=r"\tau(n)", xticks=[1, 20, 40, 60, 80, 100],
           yticks=[2, 4, 6, 8, 10, 12], over=2)
    for n in range(1, N + 1):
        col = "series2" if n in REC else "series1"
        c.segment((n, 0), (n, TAU[n]), color=col, width=1.6)
    for n in (12, 60):
        c.label((n, TAU[n]), str(n), pos="above", size="scriptsize", color="series2")
