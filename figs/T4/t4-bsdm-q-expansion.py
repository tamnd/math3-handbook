"""T4, Chapter 12, fig:bsdm-q-expansion.

The coefficients b_p of the cusp form f_11 = q prod (1 - q^n)^2 (1 - q^(11n))^2 of level 11 (bars) and the
numbers a_p = p + 1 - N_p of the curve y^2 + y = x^3 - x^2 (dots), for the 25 primes p < 100. Grey curves show
the Hasse bounds +-2 sqrt(p).

The method: the program multiplies out the product modulo q^100 in integers, and counts the points of the
curve modulo each prime p < 100 by brute force over all pairs (x, y), with the point at infinity. At p = 11 the
cubic is singular and the count includes the node, which gives a_11 = 1. The script checks that b_p = a_p at
every prime, the first twenty coefficients of Section 12.4, and |a_p| <= 2 sqrt(p).
"""

import math

from mhb.figlib import FULL, figure

M = 100


def form():
    b = [0] * M
    b[1] = 1
    for n in range(1, M):
        for step in (n, 11 * n):
            if step >= M:
                continue
            for _ in range(2):
                for k in range(M - 1, step - 1, -1):
                    b[k] -= b[k - step]
    return b


def count(p):
    n = 1
    for x in range(p):
        for y in range(p):
            if (y * y + y - x ** 3 + x * x) % p == 0:
                n += 1
    return n


B = form()
assert B[1:21] == [1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2, 4, 4, -1, -4, -2, 4, 0, 2]
PRIMES = [p for p in range(2, M) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
assert len(PRIMES) == 25
A = {p: p + 1 - count(p) for p in PRIMES}
assert all(A[p] == B[p] for p in PRIMES)
assert A[11] == 1 and A[2] == -2 and A[3] == -1
assert all(abs(A[p]) <= 2 * math.sqrt(p) for p in PRIMES)
assert max(abs(A[p]) for p in PRIMES) == 15

ALT = ("Bars at the 25 primes below 100, up or down from a grey zero line, with a dot at the tip of each bar. "
       "Two grey curves, the square root bound, open out from about plus and minus 3 at p = 2 to about plus "
       "and minus 20 at p = 97. Every bar and dot stays between them.")


@figure("t4-bsdm-q-expansion", size=(FULL, 2.7), aspect="auto", alt=ALT)
def q_expansion(c):
    c.view(-6, 112, -26, 25)
    c.axes(0, 100, -22, 21, xlabel="p", ylabel="", xticks=(10, 20, 30, 40, 50, 60, 70, 80, 90),
           yticks=(-20, -10, 0, 10, 20), origin=(0, -22), zero="", over=3)
    c.path([(0, 0), (100, 0)], color="muted", width=0.4)
    c.function(lambda t: 2 * math.sqrt(t), 2, 100, color="muted", width=0.6)
    c.function(lambda t: -2 * math.sqrt(t), 2, 100, color="muted", width=0.6)
    for p in PRIMES:
        c.region([(p - 0.9, 0), (p + 0.9, 0), (p + 0.9, B[p]), (p - 0.9, B[p])], color="series1", k=0.55)
        c.point((p, A[p]), color="series2", r=1.4)
    c.label((100, 20), r"\pm 2\sqrt{p}", pos="right", size="footnotesize", color="muted")
    c.point((10, 19), color="series2", r=1.4)
    c.text((11.5, 19), "$a_p$ of the curve", pos="right", size="footnotesize")
    c.region([(9.1, 14.3), (10.9, 14.3), (10.9, 16.3), (9.1, 16.3)], color="series1", k=0.55)
    c.text((11.5, 15.3), "$b_p$ of the form", pos="right", size="footnotesize")
