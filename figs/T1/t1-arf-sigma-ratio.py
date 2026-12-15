"""T1, Chapter 5, fig:arf-sigma-ratio. The ratio sigma(n)/n for n <= 200.

Each n is a dot at height sigma(n)/n. The line at height 2 separates the deficient numbers (below) from the abundant
numbers (above); the perfect numbers 6 and 28 lie on it. The primes give the lowest dots, just above 1. There are 46
abundant numbers up to 200, all even, the least being 12. The program computes sigma directly and checks these facts.
"""

from mhb.figlib import FULL, figure

N = 200
SIG = [0] + [sum(d for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]
PERF = [n for n in range(1, N + 1) if SIG[n] == 2 * n]
AB = [n for n in range(1, N + 1) if SIG[n] > 2 * n]
assert PERF == [6, 28] and len(AB) == 46 and AB[0] == 12 and all(n % 2 == 0 for n in AB)
assert 945 > N  # the least odd abundant number is beyond the plot

ALT = ("Dots for n from 1 to 200 at height sigma(n) divided by n, between 1 and about 3.2. A horizontal line at "
       "height 2 is labelled perfect. The dots at 6 and 28 lie on the line and are marked. Dots above the line are "
       "orange (abundant numbers, all even here), dots below are blue. The primes form a low band just above 1.")


@figure("t1-arf-sigma-ratio", size=(FULL, 2.1), alt=ALT, aspect="auto")
def ratio(c):
    c.axes(0, N + 8, 0.8, 3.3, xlabel="n", ylabel=r"\sigma(n)/n", xticks=[1, 50, 100, 150, 200],
           yticks=[1, 2, 3], origin=(0, 0.8), zero="", over=0.2)
    c.segment((0, 2), (N + 2, 2), color="muted", width=0.5, dash="dashed")
    c.text((N + 2, 2), "perfect", pos="right", size="scriptsize", color="muted")
    for n in range(1, N + 1):
        r = SIG[n] / n
        col = "series2" if r > 2 else "series1"
        c.point((n, r), color=col, r=0.9)
    for n in PERF:
        c.point((n, 2), color="ink", r=1.8)
        c.label((n, 2), str(n), pos="above", size="scriptsize")
