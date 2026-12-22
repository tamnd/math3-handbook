"""N9, Chapter 8, fig:pne-hadamard. A continuous boundary function with an infinite Dirichlet integral.

(a) The partial sums of g(theta) = sum of n^(-2) sin(n! theta) with 3 and with 5 terms on [0, pi]. (b) The sums of
n!/n^4 for n up to N, which are the Dirichlet integrals over the disc divided by pi, on a logarithmic scale. The program
checks the bound 0.182 of the tail, and that the terms n!/n^4 grow from n = 5 on.
"""

import math

from mhb.figlib import FULL, figure

tail = math.pi ** 2 / 6 - sum(1 / n ** 2 for n in range(1, 6))
assert 0.181 < tail < 0.182

SUMS = []
for n in range(1, 11):
    SUMS.append((SUMS[-1] if SUMS else 0) + math.factorial(n) / n ** 4)
assert all(math.factorial(n + 1) / (n + 1) ** 4 > math.factorial(n) / n ** 4 for n in range(5, 12))
assert 1 < SUMS[1] < SUMS[4] < 2 and 400 < SUMS[9] < 440


def partial(terms):
    return lambda a: sum(math.sin(math.factorial(n) * a) / n ** 2 for n in range(1, terms + 1))


ALT = ("Two panels. Left: two curves over the interval from 0 to pi. The curve with 3 terms is smooth with some waves. "
       "The curve with 5 terms runs close to it with many fine teeth. Right: ten dots on a logarithmic scale; they are "
       "between 1 and 2 up to N = 5, and then they rise faster and faster to about 432 at N = 10.")


@figure("n9-pne-hadamard", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def hadamard(left, right):
    left.axes(0, math.pi, -0.3, 1.5, xlabel="", ylabel="", xticks=[math.pi / 2, math.pi],
              xticklabels=[r"\frac{\pi}{2}", ""], yticks=[0.5, 1, 1.5], over=0.12)
    left.function(partial(5), 0, math.pi, n=2400, color="series2", width=0.5)
    left.function(partial(3), 0, math.pi, n=400, color="ink", width=0.9)
    left.label((math.pi + 0.14, 0), r"\theta", pos="right", gap=3)
    left.label((math.pi, 0), r"\pi", pos="below", gap=10)
    left.caption = "partial sums of $g$"
    right.axes(0, 10, 0, 3, xlabel="N", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3],
               yticklabels=["10", "10^2", "10^3"], zero="1", over=0.25)
    right.path([(n, math.log10(s)) for n, s in enumerate(SUMS, 1)], color="muted", width=0.5)
    for n, s in enumerate(SUMS, 1):
        right.point((n, math.log10(s)), color="series2", r=1.7)
    right.caption = r"$\sum_{n \le N} n! \, n^{-4}$"
