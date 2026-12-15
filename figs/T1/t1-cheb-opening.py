"""T1, Chapter 10, fig:cheb-opening. The prime counting function pi(x) for x <= 1000 between two multiples of
x/log x.

The staircase pi(x) climbs to pi(1000) = 168. The lower curve is x/log x and the upper one 1.26 x/log x. The program
checks on a fine grid that pi(x) lies between them for 17 <= x <= 1000, and that the largest value of
pi(x) log x / x for 2 <= x <= 1000 is about 1.2551, at x = 113.
"""

import math

from mhb.figlib import FULL, figure

N = 1000
SIEVE = [False, False] + [True] * (N - 1)
for i in range(2, 32):
    if SIEVE[i]:
        for j in range(i * i, N + 1, i):
            SIEVE[j] = False
PRIMES = [p for p in range(N + 1) if SIEVE[p]]
assert len(PRIMES) == 168


def pi(x):
    return sum(1 for p in PRIMES if p <= x)


for k in range(170, 10001):
    x = k / 10
    assert x / math.log(x) <= pi(x) <= 1.26 * x / math.log(x)
TOP = max((pi(x) * math.log(x) / x, x) for x in range(2, N + 1))
assert abs(TOP[0] - 1.2551) < 1e-4 and TOP[1] == 113

ALT = ("The staircase pi(x) for x from 0 to 1000, rising by one at each prime to 168 at x = 1000. Below it runs the "
       "smooth curve x/log x and above it the curve 1.26 x/log x; from x = 17 on the staircase stays between the two.")


@figure("t1-cheb-opening", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, N + 10, 0, 190, xlabel="x", ylabel="", xticks=[200, 400, 600, 800, 1000], yticks=[50, 100, 150],
           over=15)
    pts, prev = [(0, 0)], 0
    for p in PRIMES:
        pts += [(p, prev), (p, prev + 1)]
        prev += 1
    pts.append((N, prev))
    c.path(pts, color="ink", width=0.7)
    xs = [2 + (N - 2) * (i / 200) ** 1.5 for i in range(201)]
    c.curve([(x, x / math.log(x)) for x in xs if x >= 10], color="series1", width=0.9)
    c.curve([(x, 1.26 * x / math.log(x)) for x in xs if x >= 10], color="series2", width=0.9)
    c.label((N, 168), r"\pi(x)", pos="right", size="scriptsize")
    c.label((N, N / math.log(N)), r"x/\log x", pos="right", size="scriptsize", color="series1")
    c.label((N, 1.26 * N / math.log(N)), r"1.26\, x/\log x", pos="right", size="scriptsize", color="series2")
